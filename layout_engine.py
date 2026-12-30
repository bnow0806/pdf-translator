"""레이아웃 보존 PDF 번역 (qa_agent / gui_translator 와 동일 파이프라인)."""
from __future__ import annotations

import threading
from collections import Counter
from pathlib import Path

import fitz

from translate_core import (
    LINE_HEIGHT_RATIO,
    LINE_HEIGHT_RATIO_LATIN,
    PARA_GAP_RATIO,
    TranslationAPIError,
    _insert_ko_text,
    _is_cjk_lang,
    _select_output_font,
    _wrap_lines,
    translate_paragraphs_parallel,
)


class TranslationCancelled(Exception):
    pass


def _report(cb, pct: float, msg: str) -> None:
    if cb:
        cb(int(max(0, min(100, pct))), msg)


def translate_pdf_layout(
    inp: Path,
    out: Path,
    src_lang: str = "auto",
    tgt_lang: str = "ko",
    max_pages: int = 999_999,
    cancel: threading.Event | None = None,
    progress_cb=None,
) -> None:
    cancel = cancel or threading.Event()
    src_lang = src_lang or "auto"

    out_font = _select_output_font(tgt_lang)
    lh_ratio = LINE_HEIGHT_RATIO if _is_cjk_lang(tgt_lang) else LINE_HEIGHT_RATIO_LATIN

    doc = fitz.open(str(inp))
    total = min(len(doc), max_pages)
    _report(progress_cb, 2, f"1/3 텍스트 추출 (0/{total}p)")

    page_blocks = []
    for pidx in range(total):
        if cancel.is_set():
            doc.close()
            raise TranslationCancelled()
        page = doc[pidx]
        raw_blks = page.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)["blocks"]
        result = []
        for blk in raw_blks:
            if blk.get("type") != 0:
                continue
            spans = []
            for line in blk["lines"]:
                for sp in line["spans"]:
                    clean = " ".join(sp["text"].split())
                    if clean:
                        spans.append({**sp, "text": clean})
            if not spans:
                continue
            result.append(
                {
                    "text": " ".join(sp["text"] for sp in spans),
                    "spans": spans,
                    "bbox": fitz.Rect(blk["bbox"]),
                }
            )
        page_blocks.append(result)
        _report(progress_cb, 2 + (pidx + 1) / max(total, 1) * 8, f"1/3 텍스트 추출 ({pidx + 1}/{total}p)")

    all_texts = [b["text"] for pb in page_blocks for b in pb]

    def prog_translate(done, tot):
        _report(progress_cb, 10 + done / max(tot, 1) * 75, f"2/3 번역 중 {done}/{tot}")

    _report(progress_cb, 10, f"2/3 번역 시작 ({src_lang} → {tgt_lang})")
    translated = translate_paragraphs_parallel(
        all_texts, src_lang, tgt_lang, prog_translate, cancel
    )
    if cancel.is_set():
        doc.close()
        raise TranslationCancelled()

    if all_texts:
        unchanged = sum(
            1
            for a, b in zip(all_texts, translated)
            if a.strip() and a.strip() == (b or "").strip()
        )
        if unchanged >= max(1, int(len(all_texts) * 0.85)):
            doc.close()
            raise TranslationAPIError(
                "번역이 거의 반영되지 않았습니다. Google 번역 한도(429) 또는 네트워크 "
                "문제일 수 있습니다. 잠시 후 다시 시도하세요."
            )

    SPECIAL_CHARS = 400
    page_img_rects = []
    page_draw_zones = []
    special_pages = set()
    for pidx in range(total):
        raw_blks = doc[pidx].get_text(
            "dict",
            flags=fitz.TEXT_PRESERVE_WHITESPACE | fitz.TEXT_PRESERVE_IMAGES,
        )["blocks"]
        imgs = [fitz.Rect(b["bbox"]) for b in raw_blks if b.get("type") == 1]
        page_img_rects.append(imgs)
        drawings = doc[pidx].get_drawings()
        page_rect = doc[pidx].rect
        page_area = page_rect.get_area()
        sig = []
        for d in drawings:
            r = fitz.Rect(d["rect"])
            if r.height < 30 and r.width > r.height * 5:
                continue
            clipped = (r & page_rect).get_area()
            if 500 <= clipped < page_area * 0.8:
                sig.append(r)
        if sig:
            dz = sig[0]
            for r in sig[1:]:
                dz |= r
            page_draw_zones.append(dz)
        else:
            page_draw_zones.append(fitz.Rect())
        if sum(len(blk["text"]) for blk in page_blocks[pidx]) < SPECIAL_CHARS:
            special_pages.add(pidx)

    _BG_THRESH = 3
    background_imgs = []
    for pidx in range(total):
        bg = set()
        for i_idx, img_r in enumerate(page_img_rects[pidx]):
            cnt = sum(
                1
                for blk in page_blocks[pidx]
                if (blk["bbox"] & img_r).get_area() > blk["bbox"].get_area() * 0.4
            )
            if cnt >= _BG_THRESH:
                bg.add(i_idx)
        background_imgs.append(bg)

    for pidx in range(total):
        pblks = page_blocks[pidx]
        if not pblks:
            continue
        for blk in pblks:
            for sp in blk["spans"]:
                doc[pidx].add_redact_annot(fitz.Rect(sp["bbox"]), fill=None)
        doc[pidx].apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

    for pidx in range(total):
        bg_list = [page_img_rects[pidx][i] for i in background_imgs[pidx]]
        if bg_list:
            page = doc[pidx]
            for img_r in bg_list:
                page.add_redact_annot(img_r, fill=(1, 1, 1))
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_PIXELS)

    all_x0 = [round(blk["bbox"].x0) for pb in page_blocks for blk in pb]
    all_x1 = [round(blk["bbox"].x1) for pb in page_blocks for blk in pb]
    doc_ax0 = Counter(all_x0).most_common(1)[0][0] if all_x0 else 50
    doc_ax1 = Counter(all_x1).most_common(1)[0][0] if all_x1 else 550

    def _content_area(pblks):
        if not pblks:
            return None
        bboxes = [blk["bbox"] for blk in pblks]
        return (
            doc_ax0,
            doc_ax1,
            min(b.y0 for b in bboxes),
            max(b.y1 for b in bboxes),
        )

    page_areas = [_content_area(page_blocks[p]) for p in range(total)]
    valid = [a for a in page_areas if a]

    def _med(lst):
        s = sorted(lst)
        return s[len(s) // 2]

    std_area = (
        (doc_ax0, doc_ax1, _med([a[2] for a in valid]), _med([a[3] for a in valid]))
        if valid
        else (50, 550, 50, 750)
    )

    def _is_inplace(blk_bbox, pidx, blk=None):
        blk_area = blk_bbox.get_area()
        if blk_area <= 0:
            return False
        for img_r in page_img_rects[pidx]:
            if (blk_bbox & img_r).get_area() > blk_area * 0.4:
                return True
            if blk:
                for sp in blk.get("spans", []):
                    sp_r = fitz.Rect(sp["bbox"])
                    sp_a = sp_r.get_area()
                    if sp_a > 0 and (sp_r & img_r).get_area() > sp_a * 0.5:
                        return True
        if pidx < len(page_draw_zones):
            dz = page_draw_zones[pidx]
            if not dz.is_empty and (blk_bbox & dz).get_area() > blk_area * 0.4:
                return True
        return False

    regular_q = []
    special_map = {}
    inplace_map = {}
    b_idx = 0
    for pidx in range(total):
        for blk in page_blocks[pidx]:
            t_text = translated[b_idx]
            b_idx += 1
            if not t_text or not t_text.strip():
                continue
            spans = blk["spans"]
            sz_w = {}
            for s in spans:
                k = round(s["size"], 1)
                sz_w[k] = sz_w.get(k, 0) + len(s["text"])
            size = max(sz_w, key=sz_w.get)
            raw_c = spans[0].get("color", 0)
            color = (
                (
                    ((raw_c >> 16) & 0xFF) / 255,
                    ((raw_c >> 8) & 0xFF) / 255,
                    (raw_c & 0xFF) / 255,
                )
                if isinstance(raw_c, int)
                else (raw_c or (0, 0, 0))
            )
            item = {"text": t_text, "size": size, "color": color}
            if pidx in special_pages:
                special_map.setdefault(pidx, []).append(item)
            elif _is_inplace(blk["bbox"], pidx, blk):
                inplace_map.setdefault(pidx, []).append((blk["bbox"], t_text, size, color))
            else:
                regular_q.append(item)

    if regular_q:
        size_counts = Counter(round(item["size"]) for item in regular_q)
        body_size = float(size_counts.most_common(1)[0][0])
        for item in regular_q:
            if abs(item["size"] - body_size) <= 2.0:
                item["size"] = body_size

    page_w = doc[0].rect.width
    page_h = doc[0].rect.height

    def _get_area(pidx):
        a = page_areas[pidx] if pidx < len(page_areas) and page_areas[pidx] else std_area
        return a

    def _place(page, ax0, ax1, ay0, ay1, queue, pidx_=None):
        col = fitz.Rect(ax0, ay0, ax1, ay1)
        skips = sorted(
            [
                r
                for r in (
                    page_img_rects[pidx_]
                    if pidx_ is not None and pidx_ < len(page_img_rects)
                    else []
                )
                if r.intersects(col)
            ],
            key=lambda r: r.y0,
        )
        if pidx_ is not None and pidx_ < len(page_draw_zones):
            dz = page_draw_zones[pidx_]
            if not dz.is_empty and dz.intersects(col):
                skips.append(dz)
                skips.sort(key=lambda r: r.y0)

        def _skip(y, sz=0):
            changed = True
            while changed:
                changed = False
                for r in skips:
                    if y < r.y1 and y + sz >= r.y0:
                        y = r.y1 + 4
                        changed = True
            return y

        y = _skip(ay0)
        tws = {}
        bw = max(ax1 - ax0, 1.0)
        while queue:
            item = queue[0]
            size = item["size"]
            lh = size * lh_ratio
            gap = size * PARA_GAP_RATIO
            y = _skip(y, lh)
            if y + size > ay1:
                break
            lines = _wrap_lines(item["text"], bw, out_font, size)
            color = item["color"]
            if color not in tws:
                tws[color] = fitz.TextWriter(page.rect, color=color)
            tw = tws[color]
            rendered = 0
            for line in lines:
                y = _skip(y, lh)
                if y + size > ay1:
                    break
                tw.append((ax0, y + size), line, font=out_font, fontsize=size)
                y += lh
                rendered += 1
            if rendered < len(lines):
                queue[0] = {**item, "text": " ".join(lines[rendered:])}
                break
            queue.pop(0)
            y += gap
        for tw in tws.values():
            tw.write_text(page)

    _report(progress_cb, 88, "3/3 레이아웃에 텍스트 삽입 중...")
    pidx = 0
    while True:
        if not regular_q and not special_map:
            break
        if pidx >= len(doc):
            if not regular_q:
                break
            doc.new_page(width=page_w, height=page_h)
        page = doc[pidx]
        ax0, ax1, ay0, ay1 = _get_area(pidx)
        if pidx in special_pages and pidx < total:
            _place(page, ax0, ax1, ay0, ay1, special_map.pop(pidx, []), pidx_=pidx)
        else:
            _place(page, ax0, ax1, ay0, ay1, regular_q, pidx_=pidx)
        pidx += 1
        if pidx % 3 == 0:
            _report(progress_cb, 88 + min(pidx, total) / max(total, 1) * 10, f"3/3 삽입 {min(pidx, total)}/{total}p")

    for ip_pidx, items in inplace_map.items():
        page = doc[ip_pidx]
        for bbox, _t, _s, _c in items:
            page.add_redact_annot(fitz.Rect(bbox), fill=(1, 1, 1))
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_PIXELS)

    for ip_pidx, items in inplace_map.items():
        page = doc[ip_pidx]
        for bbox, text, size, color in items:
            _insert_ko_text(page, bbox, text, out_font, size, color, lh_ratio=lh_ratio)

    out.parent.mkdir(parents=True, exist_ok=True)
    _report(progress_cb, 99, "PDF 저장 중...")
    try:
        doc.subset_fonts(False)
    except Exception:
        pass
    doc.save(str(out), deflate=True, garbage=4)
    doc.close()
    _report(progress_cb, 100, "완료")