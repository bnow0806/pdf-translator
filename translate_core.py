"""PyMuPDF 레이아웃 번역 — GUI(tkinter) 없이 공유하는 코어."""
from __future__ import annotations

import os
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

LINE_HEIGHT_RATIO = 1.75
LINE_HEIGHT_RATIO_LATIN = 1.65
PARA_GAP_RATIO = 0.6

KO_FONT_CANDIDATES = [
    "/mnt/c/Windows/Fonts/batang.ttc",
    "/mnt/c/Windows/Fonts/malgun.ttf",
    "C:/Windows/Fonts/batang.ttc",
    "C:/Windows/Fonts/malgun.ttf",
    "C:/Windows/Fonts/KoPubBatangMedium.ttf",
    "C:/Windows/Fonts/NanumMyeongjo.ttf",
    "C:/Windows/Fonts/HANBatang.ttf",
]

_CJK_LANG_PREFIXES = {"ko", "ja", "zh"}

SEP = "\n◆◆◆\n"
MAX_CHARS = 4800
WORKERS = 2

_tl_cache: dict = {}
_api_lock = threading.Lock()
_last_api_ts = 0.0
_MIN_API_INTERVAL = 0.4


class TranslationAPIError(RuntimeError):
    pass


def _throttle_api() -> None:
    global _last_api_ts
    with _api_lock:
        wait = _MIN_API_INTERVAL - (time.monotonic() - _last_api_ts)
        if wait > 0:
            time.sleep(wait)
        _last_api_ts = time.monotonic()


def _norm_lang(code: str) -> str:
    if not code or code == "auto":
        return "auto"
    return code.replace("_", "-").lower()


def _google_translate(text: str, source: str, target: str) -> str:
    if not text or not text.strip():
        return text
    sl = _norm_lang(source)
    tl = _norm_lang(target)
    clients = ("gtx", "dict-chrome-ex", "webapp")
    for attempt in range(6):
        _throttle_api()
        client = clients[attempt % len(clients)]
        try:
            r = requests.get(
                "https://translate.googleapis.com/translate_a/single",
                params={
                    "client": client,
                    "sl": sl,
                    "tl": tl,
                    "dt": "t",
                    "q": text,
                },
                headers={
                    "User-Agent": (
                        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/120.0.0.0 Safari/537.36"
                    )
                },
                timeout=45,
            )
            if "/sorry/" in r.url or (r.status_code == 429 and "<title>sorry" in r.text[:600].lower()):
                # Google이 이 IP를 자동요청으로 보고 캡차 페이지로 돌린 상태. 재시도해도 소용없다.
                raise TranslationAPIError(
                    "Google 번역이 이 PC(IP)의 요청을 일시 차단했습니다(자동 요청 감지). "
                    "보통 몇 시간 뒤 풀립니다. 급하면 다른 네트워크(핫스팟 등)에서 시도하세요."
                )
            if r.status_code == 429:
                time.sleep(1.5 * (attempt + 1) + random.random())
                continue
            r.raise_for_status()
            data = r.json()
            if isinstance(data, list) and data and isinstance(data[0], list):
                out = "".join(part[0] for part in data[0] if part and part[0])
                if out.strip():
                    return out
        except requests.RequestException:
            time.sleep(1.0 + attempt * 0.5)
    try:
        from deep_translator import GoogleTranslator

        _throttle_api()
        out = GoogleTranslator(source=sl, target=tl).translate(text)
        if isinstance(out, str) and out.strip():
            return out
    except Exception:
        pass
    raise TranslationAPIError(
        "Google 번역에 실패했습니다. 요청이 너무 많거나 네트워크 문제일 수 있습니다. "
        "1~2분 후 다시 시도해 주세요."
    )


def _is_cjk_lang(lang_code: str) -> bool:
    return lang_code.lower().split("-")[0] in _CJK_LANG_PREFIXES


def _select_output_font(tgt_lang: str):
    import fitz as _fitz

    if _is_cjk_lang(tgt_lang):
        path = next((p for p in KO_FONT_CANDIDATES if os.path.exists(p)), None)
        return _fitz.Font(fontfile=path) if path else _fitz.Font("cjk")
    return _fitz.Font("helv")


def _wrap_lines(text, bbox_w, font, fontsize):
    cache = _tl_cache

    def _tl(t):
        k = (font.name, t, fontsize)
        v = cache.get(k)
        if v is None:
            cache[k] = v = font.text_length(t, fontsize)
        return v

    space_w = _tl(" ")

    def _char_split(w):
        parts, part, pw = [], "", 0.0
        for ch in w:
            cw = _tl(ch)
            if pw + cw <= bbox_w:
                part += ch
                pw += cw
            else:
                if part:
                    parts.append(part)
                part, pw = ch, cw
        if part:
            parts.append(part)
        return parts

    words = text.split()
    lines, cur_words, cur_w = [], [], 0.0
    for w in words:
        ww = _tl(w)
        extra = (space_w if cur_words else 0.0) + ww
        if cur_w + extra <= bbox_w:
            cur_words.append(w)
            cur_w += extra
        else:
            if cur_words:
                lines.append(" ".join(cur_words))
            if ww > bbox_w:
                for part in _char_split(w):
                    lines.append(part)
                cur_words, cur_w = [], 0.0
            else:
                cur_words, cur_w = [w], ww
    if cur_words:
        lines.append(" ".join(cur_words))
    return lines


def _insert_ko_text(page, bbox, text, font, fontsize, color=(0, 0, 0), lh_ratio=LINE_HEIGHT_RATIO):
    import fitz as _fitz

    bw = max(bbox.x1 - bbox.x0, 1.0)
    bh = bbox.y1 - bbox.y0
    size = max(fontsize, 6.0)
    while size > 6.0:
        lines = _wrap_lines(text, bw, font, size)
        bh_eff = max(bh - 1.0, bh * 0.9)
        if len(lines) * size * lh_ratio <= bh_eff or size <= 6.0:
            break
        size -= 0.5
    lh = size * lh_ratio
    y = bbox.y0 + size
    clip_y = bbox.y1 - size * 0.2
    tw = _fitz.TextWriter(page.rect, color=color)
    for line in _wrap_lines(text, bw, font, size):
        if y > clip_y:
            break
        tw.append((bbox.x0, y), line, font=font, fontsize=size)
        y += lh
    tw.write_text(page)


def _safe_translate(text: str, source: str, target: str) -> str:
    return _google_translate(text, source, target)


def _translate_joined(items: list, source: str, target: str) -> list:
    if not items:
        return []
    idxs = [i for i, _ in items]
    texts = [t if isinstance(t, str) else "" for _, t in items]
    if len(texts) > 1:
        joined = SEP.join(texts)
        raw = _google_translate(joined, source, target)
        parts = raw.split(SEP)
        if len(parts) == len(texts):
            return list(zip(idxs, parts))
    if len(items) == 1:
        return [(idxs[0], _safe_translate(texts[0], source, target))]
    mid = len(items) // 2
    return _translate_joined(items[:mid], source, target) + _translate_joined(
        items[mid:], source, target
    )


def _build_chunks(non_empty: list) -> list:
    chunks, cur, cur_len = [], [], 0
    sep_len = len(SEP)
    for item in non_empty:
        text = item[1] if isinstance(item[1], str) else ""
        text_len = len(text)
        extra = sep_len if cur else 0
        if cur_len + extra + text_len > MAX_CHARS and cur:
            chunks.append(cur)
            cur, cur_len = [item], text_len
        else:
            cur.append(item)
            cur_len += extra + text_len
    if cur:
        chunks.append(cur)
    return chunks


def translate_paragraphs_parallel(all_texts, source, target, progress_cb, cancel):
    safe_texts = [t if isinstance(t, str) else "" for t in all_texts]
    result = list(safe_texts)
    non_empty = [(i, t) for i, t in enumerate(safe_texts) if t.strip()]
    if not non_empty:
        return result
    chunks = _build_chunks(non_empty)
    total = len(non_empty)
    done = 0
    ok_chunks = 0
    first_err = None
    lock = threading.Lock()

    def do_chunk(chunk):
        nonlocal done, ok_chunks
        if cancel.is_set():
            return
        pairs = _translate_joined(chunk, source, target)
        if not pairs:
            raise TranslationAPIError("번역 결과가 비어 있습니다.")
        with lock:
            for idx, text in pairs:
                result[idx] = text if isinstance(text, str) else safe_texts[idx]
            done += len(chunk)
            ok_chunks += 1
            progress_cb(done, total)

    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futures = [ex.submit(do_chunk, c) for c in chunks]
        for f in as_completed(futures):
            if cancel.is_set():
                break
            try:
                f.result()
            except TranslationAPIError as e:
                first_err = first_err or e
                if "차단" in str(e):
                    for x in futures:  # 남은 묶음은 보내지 않음
                        x.cancel()
                    break
            except Exception as e:
                first_err = first_err or e
    # 한 묶음도 번역되지 않았으면 실제 원인을 그대로 올린다 (일부 실패는 원문 유지로 진행)
    if first_err is not None and ok_chunks == 0 and not cancel.is_set():
        raise first_err if isinstance(first_err, TranslationAPIError) else TranslationAPIError(str(first_err))
    return result