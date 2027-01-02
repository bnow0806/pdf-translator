#!/usr/bin/env python3
"""book/index.html 을 파일 하나짜리 HTML 로 묶는다 (lib/·아이콘을 안에 넣음).

결과: ../PDF번역기.html  — 이 파일만 주면 더블클릭으로 바로 열린다.
사용: python3 build-single.py            내 PC용 (AI 요약·질문 열쇠 포함)
      python3 build-single.py --public   배포용 (열쇠 없음 → 요약·질문 버튼이 안 보임), ../dist/pdf-translator.html
      python3 build-single.py --claude   Claude 웹앱(아티팩트)용 (번역과 AI 를 보는 사람의 Claude 계정으로), ../dist/readie-claude.html
      python3 build-single.py --plugin   /readie:setup 플러그인에 넣을 같은 웹앱, ../plugin/skills/setup/readie.html
"""
import base64
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLIC = "--public" in sys.argv
PLUGIN = "--plugin" in sys.argv
CLAUDE = PLUGIN or "--claude" in sys.argv
OUT = ROOT.parent / ("plugin/skills/setup/readie.html" if PLUGIN else "dist/readie-claude.html" if CLAUDE else "dist/pdf-translator.html" if PUBLIC else "PDF번역기.html")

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

token_file = ROOT.parent / ".ai_token"   # server.py 가 처음 켜질 때 만든다
if CLAUDE:
    sys.path.insert(0, str(ROOT.parent))
    import ai_paper as ai   # 지시문은 PC 판과 한 벌만 둔다

    prompts = {k: getattr(ai, k) for k in ("RULES", "SUMMARY", "QUIZ", "GUIDE", "HIGHLIGHT", "HIGHLIGHT_DECK", "SUMMARY_STD", "QUIZ_STD", "GUIDE_STD", "HIGHLIGHT_STD", "SUMMARY_LECTURE", "QUIZ_LECTURE", "GUIDE_LECTURE", "HIGHLIGHT_LECTURE", "DIGEST", "TITLE", "FOLLOW", "MAX_HISTORY")}
    prompts["heads"] = {"section": "section", "figure": "figure", "cite": "citation", "translate": "selection"}
    prompts["tasks"] = {k: getattr(ai, k.upper()) for k in ("explain", "section", "figure", "cite", "translate", "infographic")}
    data = json.dumps(prompts, ensure_ascii=False).replace("<", "\\u003c")
    html = swap(html, "const AI_TOKEN = '';", "const AI_TOKEN = 'claude';")   # AI 버튼을 켠다. 열쇠는 쓰지 않는다
    html = swap(html, "<title>Readie</title>", '<title>Readie</title>\n<meta name="claude:search" content="Readie는 영어 논문 PDF를 한국어로 번역해 읽는 앱이다. PDF를 고르면 번역본을 한 단으로 보여 주고, 요약, 질문, 인포그래픽, 퀴즈, 해설 페이지, 하이라이트, 라이브러리를 쓸 수 있다. PDF translator, paper reader.">')
    html = swap(html, "if (!location.protocol.startsWith('http')) { S.serverOk = false;", "if (true) { S.serverOk = false;")   # PC 서버를 찾지 않는다
    last, rest = html.rsplit("</body>", 1)
    html = f'{last}<script type="application/json" id="readie-prompts">{data}</script>\n<script>{(ROOT / "claude.js").read_text(encoding="utf-8")}</script>\n</body>{rest}'
elif not PUBLIC and token_file.exists():
    html = swap(html, "const AI_TOKEN = '';", f"const AI_TOKEN = '{token_file.read_text().strip()}';")
elif not PUBLIC:
    print("주의: .ai_token 이 없어 요약·질문 버튼 없이 만듭니다. server.py 를 한 번 켠 뒤 다시 실행하세요.")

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

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"Created: {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")
