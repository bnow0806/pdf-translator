#!/usr/bin/env python3
"""book/index.html 을 파일 하나짜리 HTML 로 묶는다 (lib/·아이콘을 안에 넣음).

결과: ../PDF번역기.html  — 이 파일만 주면 더블클릭으로 바로 열린다.
사용: python3 build-single.py
"""
import base64
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "PDF번역기.html"

html = (ROOT / "index.html").read_text(encoding="utf-8")
pdfjs = (ROOT / "lib/pdf.min.js").read_text(encoding="utf-8")
worker = (ROOT / "lib/pdf.worker.min.js").read_text(encoding="utf-8")
icon = base64.b64encode((ROOT / "icon-192.png").read_bytes()).decode()

for name, src in (("pdf.min.js", pdfjs), ("pdf.worker.min.js", worker)):
    if "</script" in src.lower():
        raise SystemExit(f"{name} 안에 </script 가 있어 그대로 넣을 수 없습니다.")


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise SystemExit(f"index.html 에서 바꿀 부분을 찾지 못했습니다: {old!r}")
    return text.replace(old, new)


html = swap(html, '<link rel="icon" href="icon-192.png">',
            f'<link rel="icon" href="data:image/png;base64,{icon}">')
html = swap(html, '<script src="lib/pdf.min.js"></script>',
            f'<script>{pdfjs}</script>\n'
            f'<script type="text/plain" id="pdfjs-worker-src">{worker}</script>')
# 워커는 페이지 안의 소스로 직접 만든다. workerSrc 에 blob: 주소를 주면 file:// 에서
# pdf.js 의 출처 검사에 걸려 메인 스레드 처리(fake worker)로 떨어지므로 workerPort 로 넘긴다.
html = swap(html,
            "if (window.pdfjsLib) pdfjsLib.GlobalWorkerOptions.workerSrc = assetUrl('lib/pdf.worker.min.js');",
            "if (window.pdfjsLib) pdfjsLib.GlobalWorkerOptions.workerPort = new Worker(URL.createObjectURL(new Blob("
            "[document.getElementById('pdfjs-worker-src').textContent], {type: 'text/javascript'})));")

# 필요할 때만 푸는 큰 자료(글자 인식·PDF 저장용): gzip+base64 로 넣고 assetBytes() 가 꺼낸다
ASSETS = ("tesseract.min.js", "ocr-worker.js", "eng.traineddata.gz",
          "jspdf.umd.min.js", "NanumGothic-Regular.ttf", "NanumGothic-Bold.ttf",
          "Pretendard-Medium.subset.woff2", "Pretendard-Bold.subset.woff2")
tags = "\n".join(
    f'<script type="text/plain" id="asset-{n}">'
    f'{base64.b64encode(gzip.compress((ROOT / "lib" / n).read_bytes(), 9, mtime=0)).decode()}</script>'
    for n in ASSETS)
head, tail = html.rsplit("</body>", 1)
html = f"{head}{tags}\n</body>{tail}"

OUT.write_text(html, encoding="utf-8")
print(f"Created: {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")
