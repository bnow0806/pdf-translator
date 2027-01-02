# Readie 사용 안내

[← README](../README.md) · [웹 버전](#웹-버전) · [앱 버전](#앱-버전) · [파일 구조](#파일-구조)

## 웹 버전

PC에서 파일 하나로 여는 버전입니다. 번역본은 새 탭에서 열리고, 마우스로 끌어 선택하면 그 자리에서 설명을 봅니다.

![홈: PDF를 끌어다 놓는 화면](web-1-home.png)

**그 자리 설명** — 모르는 부분을 끌어 선택하면 본문 위 작은 창에서 풀어 주고, 이어서 물을 질문을 제안합니다. (AI 기능을 켠 화면)

**요약과 토론** — 키워드, 3줄 요약, 자세한 요약을 본문 옆에서 봅니다. (AI 기능을 켠 화면)

**오토 하이라이트** — 새로운 점, 방법, 결과를 색으로 구분합니다. (AI 기능을 켠 화면)

**라이브러리** — 폴더, 태그, 평점, 노트로 논문을 정리합니다.

![라이브러리: 논문 목록과 문서 정보](web-5-library.png)

<sub>화면 속 문서는 시연용으로 직접 쓴 예시이고, 번역과 AI 답은 Claude가 쓴 것입니다. 웹 버전의 실제 번역은 Chrome이 맡으므로 문장이 다를 수 있습니다.</sub>

장면마다 사용자가 하는 일, 화면의 반응, 설계 의도, 예외 상황을 적은 [스토리보드 PDF](storyboard-web.pdf)가 있습니다.

### 사용법

1. [Releases](https://github.com/bnow0806/pdf-translator/releases/latest)에서 `pdf-translator.html`을 받아 **데스크톱 Chrome**(138 이상)으로 엽니다. 설치할 것은 없습니다.
2. PDF를 끌어다 놓으면 바로 번역합니다. 여러 편을 한꺼번에 넣으면 차례로 번역해 라이브러리에 넣습니다.
3. 끝나면 표지의 **눌러서 읽기**로 번역본을 열거나 **번역본 PDF 저장**을 누릅니다.

처음 한 번은 Chrome이 영어→한국어 번역 모델을 내려받습니다. 번역은 PC 안에서 처리되어 PDF 내용이 밖으로 나가지 않습니다.

### 기본 기능

- **논문처럼 읽기:** 한 단 연속 스크롤, 접고 펴는 목차, 본문 폭·글자 크기 조절, 원문/번역 전환, 읽던 자리 기억
- **라이브러리:** 번역한 논문을 브라우저에 보관하고 폴더·태그·평점·노트로 정리, BibTeX 복사
- **그림·표:** 원래 자리에 그림으로 넣고 설명글은 번역. 가로줄만 있는 표도 통째로 잡고, 옆으로 눕힌 표는 바로 세움
- **발표 자료:** PPT로 만든 PDF는 슬라이드를 통째로 두고, 그림 안의 영어를 같은 자리의 한국어로 바꿈
- **한국어 PDF:** 번역하지 않고 바로 열어 AI 기능을 사용
- **글자 인식:** 스캔본처럼 글자 정보가 없는 쪽만 자동 인식 (영어)
- **PDF 저장:** 글자를 선택·검색할 수 있는 PDF

### AI 기능 (선택)

- **요약·토론:** 키워드 사전, 3줄 요약, 그림이 들어간 요약, 논문 내용을 바탕으로 한 질문과 답. 근거 번호를 누르면 해당 문단으로 이동
- **끌어서 묻기:** 선택한 글을 설명·인포그래픽·번역·질문하고 하이라이트와 주석을 남김. 설명은 카드로 저장
- **그림·표·절 설명, 인용 이유, 오토 하이라이트, 퀴즈**
- **해설 페이지:** 논문 한 편을 처음 읽는 사람도 이해하게 풀어 쓴 한 장짜리 글. HTML로 저장

#### AI 기능 켜기

Releases의 HTML에는 AI 버튼이 나오지 않습니다. 직접 빌드해야 합니다. WSL에서 확인했습니다.

준비물: Python 3.8 이상, 로그인된 [Claude Code](https://code.claude.com)(`claude` 명령)

```bash
pip install -r requirements.txt
python3 server.py --no-browser      # 켜 둔다. 처음 켤 때 이 PC 전용 열쇠(.ai_token)를 만든다
python3 book/build-single.py        # → PDF번역기.html (열쇠가 들어 있으니 남에게 주지 마세요)
```

만들어진 `PDF번역기.html`을 Chrome으로 엽니다.

- **AI 기능을 쓰면 논문 글과 물어본 그림이 Claude로 전송됩니다.** 로그인한 계정의 사용량을 씁니다.
- Claude를 쓸 수 없으면 PC의 Ollama 모델이 대신 답합니다(WSL + Windows Ollama, `PDF_AI_LOCAL_MODEL`로 모델 지정). 해설 페이지는 Claude로만 만듭니다.
- 서버는 `127.0.0.1`에서만 열리고, 열쇠가 있는 화면의 요청만 받습니다.
- AI의 답은 틀릴 수 있으니 중요한 내용은 근거 번호로 원문을 확인하세요.

### 한계

- 논문 속 표 안의 글은 그림이라 번역되지 않습니다. 발표 자료의 슬라이드 안 글은 번역됩니다.
- 발표 자료 속 사진의 작은 글자는 확실히 읽힌 것만 번역합니다.
- 목차, 저자, 연도는 글자 모양으로 짐작한 것이라 빠지거나 틀릴 수 있습니다.
- 라이브러리는 그 PC의 Chrome에만 저장됩니다. 사이트 데이터를 지우면 함께 사라집니다.

### 빌드

```bash
python3 book/build-single.py --public   # → dist/pdf-translator.html (배포용, AI 버튼 없음)
python3 book/build-single.py --claude   # → dist/readie-claude.html (앱 버전용)
```

포함된 라이브러리와 글꼴의 라이선스는 [`book/lib/LICENSES.md`](../book/lib/LICENSES.md)에 있습니다.

---

## 앱 버전

태블릿에서 쓰는 버전입니다. PC를 켜 두거나 API 키를 넣을 필요 없이, 태블릿에 로그인된 **Claude 계정**이 번역과 AI 답을 맡습니다. Lenovo Idea Tab Pro에서 쓰려고 만들었습니다.

**읽기** — 화면을 한 번 누르면 브라우저 줄이 사라지고 얇은 줄 하나만 남습니다. 오른쪽 위 축소 아이콘으로 끕니다.

**길게 눌러 묻기** — 글을 길게 눌러 선택하면 설명, 인포그래픽, 하이라이트, 번역, 주석, 질문을 고를 수 있습니다.

**강의 자료** — PPT로 만든 PDF는 도형과 배치를 그대로 두고 글만 한국어로 바꿉니다.

| 원문 | 번역 |
|---|---|
| ![영어 슬라이드](app-5-slide-en.png) | ![같은 자리에 한국어가 들어간 슬라이드](app-6-slide-ko.png) |

오토 하이라이트는 강의 자료에 맞춰 핵심 개념, 방법, 결론을 칠합니다.

![하이라이트한 슬라이드](app-7-highlight.png)

자세한 내용은 [스토리보드 PDF](storyboard-app.pdf)에 있습니다.

### 구성

앱은 두 부분입니다.

- **화면:** `dist/readie-claude.html`. Claude의 비공개 웹앱(아티팩트)으로 올려 두고 씁니다.
- **아이콘:** `android/`의 작은 앱. 그 웹앱을 Chrome으로 엽니다. 화면을 고쳐도 다시 설치하지 않습니다.

### 앱 만들기

웹앱은 만든 사람만 열 수 있어서 각자 자기 계정에 한 번 설치합니다. Claude Pro 이상 요금제가 필요합니다.

#### 명령어로 설치

1. [플러그인 설정](https://claude.ai/customize/plugins)에서 **Add → Add marketplace**에 `bnow0806/pdf-translator`를 넣고 **readie**를 설치합니다.
2. [Claude Code 웹](https://claude.ai/code)에서 새 세션을 열고 `/readie:setup`을 입력합니다.
3. 알려 준 주소를 엽니다. 태블릿에서는 Chrome 메뉴의 **홈 화면에 추가**로 아이콘을 만듭니다.

터미널의 Claude Code에서는 1번 대신 아래 두 줄을 입력합니다.

```
/plugin marketplace add bnow0806/pdf-translator
/plugin install readie@readie
```

새 버전이 나오면 플러그인을 업데이트하고 `/readie:setup`을 다시 실행합니다. 같은 주소에서 바뀌므로 라이브러리는 그대로 남습니다.

#### 직접 만들기

태블릿 앱(APK)까지 만들 때 씁니다. 주소가 사람마다 달라서 **Releases에는 APK를 넣지 않았습니다.**

1. 화면 파일을 만듭니다.
   ```bash
   python3 book/build-single.py --claude
   ```
2. `dist/readie-claude.html`을 자기 Claude 계정에 비공개 아티팩트로 올립니다. Claude 답변과 파일 저장 기능을 쓰도록 선언해야 합니다. Claude Code에 아티팩트 도구가 연결되어 있으면 이 일을 맡길 수 있습니다.
3. 만들어진 주소로 APK를 만듭니다. JDK 17과 Android SDK(플랫폼 35, build-tools 35.0.0)가 필요합니다. Windows의 Git Bash에서 확인했습니다.
   ```bash
   JAVA_HOME=... ANDROID_HOME=... READIE_URL=https://claude.ai/artifact/... bash android/build.sh
   ```
4. `android/out/Readie.apk`를 태블릿에 설치합니다. 서명 열쇠는 `~/.readie-sign/`에 만들어지니 남에게 주지 마세요.

### 알아 둘 점

- **논문 글과 물어본 그림이 Claude로 전송되고, 로그인한 계정의 사용량을 씁니다.** 한 번 번역한 논문은 다시 번역하지 않습니다.
- 앱을 연 직후에는 브라우저 줄이 보입니다. Chrome은 사용자가 화면을 누른 뒤에만 전체 화면을 허용합니다.
- 전체 화면으로 바뀔 때 Chrome이 띄우는 안내는 끌 수 없습니다.
- 라이브러리는 그 태블릿에만 저장됩니다. PC와 공유되지 않습니다.

---

## 파일 구조

```
pdf-translator/
├── book/                 # 웹·앱 버전 화면 (index.html, 앱용 claude.js, 단일 HTML 빌드, 라이브러리·글꼴)
├── plugin/               # /readie:setup 플러그인 (완성된 웹앱 포함)
├── android/              # 태블릿 앱 (웹앱을 여는 아이콘, 빌드 스크립트)
├── server.py             # 로컬 서버 (웹 화면 + 레이아웃 유지 번역 API)
├── layout_engine.py      # 서버용 PDF 레이아웃 번역
├── translate_core.py     # 서버용 번역 호출
├── ai_paper.py          # AI 요약·설명·질문 (Claude Code, 예비 Ollama)
├── guide_prompt.py      # 해설 페이지 지시문
├── gui_translator.py     # 메인 애플리케이션
├── gui_translator.spec   # PyInstaller 빌드 설정
├── qa_agent.py           # QA 자동화 에이전트
├── dev_loop.py           # QA 분석 + 자동 빌드 트리거
├── requirements.txt      # 패키지 목록
├── README.md
├── docs/
│   ├── web-*.png, app-*.png       # 화면 캡처
│   ├── readie-*.gif, *-demo.mp4   # 시연 영상
│   ├── storyboard-web.pdf, storyboard-app.pdf
│   └── 개발_히스토리.md
└── dist/
    └── PDF-번역기.exe    # 빌드된 실행 파일
```

---

## 이름의 뜻

**Readie(리디)** 는 **read**(읽다)와 **buddy**(친구)에서 따온 이름입니다. 친근한 애칭처럼 끝을 -ie로 바꿨습니다. 어려운 논문을 혼자 붙들고 있지 않도록, 옆에서 같이 읽으며 쉬운 말로 풀어 주는 친구라는 뜻을 담았습니다.

아이콘의 **웃는 말풍선**은 그 친구의 얼굴입니다. 말풍선은 다른 나라 말을 옮기고 설명해 주는 대화를, **노란 반짝임**은 "아, 이런 뜻이구나" 하고 이해되는 순간을 나타냅니다.
