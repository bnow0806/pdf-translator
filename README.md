<p align="center"><img src="book/icon.svg" width="112" alt="웃고 있는 말풍선 모양의 Readie 아이콘"></p>

<h1 align="center">Readie</h1>

<p align="center"><b>논문을 함께 읽는 친구</b><br>영어 논문을 한국어로 읽고, 요약·설명·질문으로 이해하는 도구입니다.</p>

### 이름의 뜻

**Readie(리디)** 는 **read**(읽다)와 **buddy**(친구)에서 따온 이름입니다. 친근한 애칭처럼 끝을 -ie로 바꿨습니다. 어려운 논문을 혼자 붙들고 있지 않도록, 옆에서 같이 읽으며 쉬운 말로 풀어 주는 친구라는 뜻을 담았습니다.

아이콘의 **웃는 말풍선**은 그 친구의 얼굴입니다. 말풍선은 다른 나라 말을 옮기고 설명해 주는 대화를, **노란 반짝임**은 "아, 이런 뜻이구나" 하고 이해되는 순간을 나타냅니다.

---

| | 웹 버전 (PC) | 앱 버전 (태블릿) | 데스크톱 버전 |
|---|---|---|---|
| 쓰는 방법 | HTML 파일 하나를 Chrome으로 열기 | Android 앱 아이콘으로 열기 | Windows 앱 |
| 번역 | Chrome 내장 번역 (PC 안에서 처리) | 로그인한 Claude 계정 | Google 번역 |
| 결과 | 읽기 좋게 다시 배치한 번역본 + PDF 저장 | 웹 버전과 같음 | 원본 배치를 살린 PDF |
| 발표 자료 PDF | 슬라이드 그림 안에서 번역 | 웹 버전과 같음 | 미지원 |
| 스캔 PDF | 영어 글자 인식(OCR) 지원 | 지원 | 미지원 |
| 논문 분석 (AI) | 지원 ([켜는 방법](#ai-기능-켜기)) | 바로 사용 | 미지원 |
| 준비 | 없음 | [한 번 직접 만들어야 함](#앱-만들기) | 없음 |

**UI·UX 스토리보드:** [웹 버전 (PDF)](docs/storyboard-web.pdf) · [앱 버전 (PDF)](docs/storyboard-app.pdf)

---

## 웹 버전

PC에서 파일 하나로 여는 버전입니다. 번역본은 새 탭에서 열리고, 마우스로 끌어 선택하면 그 자리에서 설명을 봅니다.

![홈: PDF를 끌어다 놓는 화면](docs/web-1-home.png)

**그 자리 설명** — 모르는 부분을 끌어 선택하면 본문 위 작은 창에서 풀어 주고, 이어서 물을 질문을 제안합니다. (AI 기능을 켠 화면)

![읽기: 선택한 글을 설명하는 작은 창](docs/web-2-explain.png)

**요약과 토론** — 키워드, 3줄 요약, 자세한 요약을 본문 옆에서 봅니다. (AI 기능을 켠 화면)

![읽기: 본문과 나란히 있는 요약 창](docs/web-3-summary.png)

**오토 하이라이트** — 새로운 점, 방법, 결과를 색으로 구분합니다. (AI 기능을 켠 화면)

![읽기: 세 가지 색으로 칠한 본문](docs/web-4-highlight.png)

**라이브러리** — 폴더, 태그, 평점, 노트로 논문을 정리합니다.

![라이브러리: 논문 목록과 문서 정보](docs/web-5-library.png)

<sub>화면 속 문서는 시연용으로 직접 쓴 예시이고, 번역과 AI 답은 Claude가 쓴 것입니다. 웹 버전의 실제 번역은 Chrome이 맡으므로 문장이 다를 수 있습니다.</sub>

#### 화면 흐름

[![웹 버전 스토리보드: 첫 화면부터 라이브러리까지 11개 장면](docs/storyboard-web.png)](docs/storyboard-web.pdf)

장면마다 사용자가 하는 일, 화면의 반응, 설계 의도, 예외 상황을 적은 [스토리보드 PDF](docs/storyboard-web.pdf)가 있습니다.

### 사용법

1. [Releases](../../releases/latest)에서 `pdf-translator.html`을 받아 **데스크톱 Chrome**(138 이상)으로 엽니다. 설치할 것은 없습니다.
2. PDF를 끌어다 놓으면 바로 번역합니다.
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

포함된 라이브러리와 글꼴의 라이선스는 [`book/lib/LICENSES.md`](book/lib/LICENSES.md)에 있습니다.

---

## 앱 버전

태블릿에서 쓰는 버전입니다. PC를 켜 두거나 API 키를 넣을 필요 없이, 태블릿에 로그인된 **Claude 계정**이 번역과 AI 답을 맡습니다. Lenovo Idea Tab Pro에서 쓰려고 만들었습니다.

![앱 첫 화면: 위에 얇은 줄 하나만 남은 전체 화면](docs/app-1-home.png)

**읽기** — 화면을 한 번 누르면 브라우저 줄이 사라지고 얇은 줄 하나만 남습니다. 오른쪽 위 축소 아이콘으로 끕니다.

![앱 읽기 화면](docs/app-2-reader.png)

**길게 눌러 묻기** — 글을 길게 눌러 선택하면 설명, 인포그래픽, 하이라이트, 번역, 주석, 질문을 고를 수 있습니다.

![앱에서 선택한 글을 설명하는 창](docs/app-3-explain.png)

**요약과 토론**

![앱 요약 창](docs/app-4-summary.png)

**강의 자료** — PPT로 만든 PDF는 도형과 배치를 그대로 두고 글만 한국어로 바꿉니다.

| 원문 | 번역 |
|---|---|
| ![영어 슬라이드](docs/app-5-slide-en.png) | ![같은 자리에 한국어가 들어간 슬라이드](docs/app-6-slide-ko.png) |

오토 하이라이트는 강의 자료에 맞춰 핵심 개념, 방법, 결론을 칠합니다.

![하이라이트한 슬라이드](docs/app-7-highlight.png)

#### 화면 흐름

[![앱 버전 스토리보드: 앱 열기부터 라이브러리까지 12개 장면](docs/storyboard-app.png)](docs/storyboard-app.pdf)

자세한 내용은 [스토리보드 PDF](docs/storyboard-app.pdf)에 있습니다.

### 구성

앱은 두 부분입니다.

- **화면:** `dist/readie-claude.html`. Claude의 비공개 웹앱(아티팩트)으로 올려 두고 씁니다.
- **아이콘:** `android/`의 작은 앱. 그 웹앱을 Chrome으로 엽니다. 화면을 고쳐도 다시 설치하지 않습니다.

### 앱 만들기

웹앱은 만든 사람만 열 수 있어서 **Releases에 APK를 넣지 않았습니다.** 각자 자기 계정에 한 번 만들어야 합니다.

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

## 데스크톱 버전

PDF 파일을 Google 번역으로 자동 번역하는 데스크톱 앱입니다. API 키가 필요 없습니다.

## 주요 기능

| 기능 | 설명 |
|---|---|
| **이미지·도형 보존** | 그래프·플로우차트·배경 도형 유지, 텍스트만 교체 |
| **출판 품질 레이아웃** | 상단 여백 기준 리플로우, 1.75× 행간, 출판용 명조체 |
| **이미지 공간 자동 확보** | 그래프가 있는 페이지는 이미지 아래부터 텍스트 시작 |
| **표지·챕터 보호** | 텍스트가 적은 특수 페이지는 overflow 받지 않음 |
| **URL 줄바꿈** | 공백 없는 긴 URL도 bbox 폭에 맞게 문자 단위 분할 |
| **빠른 번역** | 블록 묶음 병렬 처리 (6개 동시 요청) |
| **드래그 앤 드롭** | PDF를 창에 끌어다 놓으면 바로 선택 |
| **진행률 표시** | 60fps easing 애니메이션, 타임스탬프 로그 |
| **설정 자동 저장** | 마지막 언어 설정 자동 기억 |

---

## 실행 방법

### 바로 실행 (권장)

```
dist/PDF-번역기.exe
```

별도 설치 없이 더블클릭으로 실행됩니다.

### 소스에서 실행

```bash
pip install -r requirements.txt
python gui_translator.py
```

---

## 사용법

1. **PDF 파일 선택** — 드래그 앤 드롭 또는 [클릭하여 선택]
2. **출력 경로 확인** — 자동 설정됨, 필요 시 변경
3. **언어 설정** — 소스 언어(자동 감지 가능), 타겟 언어 선택
4. **번역 시작** 클릭
5. 완료 후 PDF 파일이 지정 경로에 저장됨

---

## 번역 처리 흐름

```
PDF 입력
  ↓ [1/3] PyMuPDF  →  전체 텍스트 블록 추출
  ↓ [2/3] Google 번역  →  블록 묶음 병렬 번역 (6개 동시)
  ↓ [3/3] PyMuPDF  →  원문 제거 후 페이지 리플로우, PDF 저장
번역된 PDF 출력
```

---

## 출력 방식

- 원본 텍스트를 제거(`redact`)하고 페이지 상단 여백부터 순서대로 리플로우
- 배경 도형·이미지는 `PDF_REDACT_IMAGE_NONE` 플래그로 보존
- 이미지가 있는 페이지는 이미지 하단 이후부터 텍스트 배치
- 텍스트가 페이지를 넘으면 다음 페이지로 자동 이어짐 (페이지 수 증가 허용)
- 표지·챕터 오프너 등 특수 페이지는 자신의 콘텐츠만 받고 overflow 차단
- **폰트 우선순위**: KoPubBatangMedium → NanumMyeongjo → HANBatang → Batang → Malgun Gothic
- **행간**: 1.75× (한국어 출판 표준)
- **폰트 크기**: 블록 내 글자 수 기준 최빈값 사용 (각주 번호 등 소형 span 오염 방지)

---

## 요구 사항

### 실행 환경
- Windows 10 / 11 (64비트)
- Microsoft Word **불필요** (PyMuPDF로 직접 저장)
- KoPubBatang / NanumMyeongjo 등 한국어 폰트 중 하나 권장

### 소스 실행 시 패키지

```bash
pip install -r requirements.txt
```

```
# requirements.txt
requests>=2.31.0
PyMuPDF>=1.23.0
deep-translator>=1.11.0
flask>=3.0.0
tkinterdnd2>=0.4.0
customtkinter>=5.2.2
```

---

## exe 빌드 방법

```bash
python -m PyInstaller gui_translator.spec --clean
```

빌드된 파일: `dist/PDF-번역기.exe` (약 100 MB)

---

## QA 자동화

`qa_agent.py` — 번역 품질을 자동으로 평가하고 리포트를 생성합니다.

```bash
python qa_agent.py          # 번역 + 평가 (100페이지)
python dev_loop.py          # QA 리포트 분석 → 점수 ≥ 60이면 자동 빌드
```

### QA 평가 항목

| 항목 | 감점 |
|---|---|
| 빈 페이지 (원문 있는데 번역 없음) | -20점/페이지 |
| 텍스트 겹침 | -15점/페이지 |
| 과소 폰트 (6pt 이하 30% 초과) | -10점/페이지 |
| 이미지 위 텍스트 겹침 | -10점/페이지 |
| 좌우 여백 부족 | -5점/페이지 |

---

## 주의 사항

- **스캔 PDF (이미지 PDF)** 는 데스크톱 버전에서 번역되지 않습니다 (웹 버전은 글자 인식 지원)
- 번역 텍스트가 원본보다 길면 다음 페이지로 이어집니다 (페이지 수 증가 가능)
- Google 번역 무료 사용으로 **일일 요청량이 많을 경우 일시적으로 제한**될 수 있습니다

---

## 파일 구조

```
pdf-translator/
├── book/                 # 웹·앱 버전 화면 (index.html, 앱용 claude.js, 단일 HTML 빌드, 라이브러리·글꼴)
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
│   ├── storyboard-web.pdf, storyboard-app.pdf
│   └── 개발_히스토리.md
└── dist/
    └── PDF-번역기.exe    # 빌드된 실행 파일
```

---

## 번역 속도 (참고)

| 단계 | 346페이지 기준 |
|---|---|
| 텍스트 추출 | 수 초 |
| 번역 (병렬 6개) | 5 ~ 10분 |
| PDF 저장 | 수 초 ~ 1분 |
| **총계** | **약 6 ~ 12분** |

---

## 라이선스

개인·사내 사용 목적으로 자유롭게 사용 가능합니다.  
Google 번역 사용 시 [Google 서비스 약관](https://policies.google.com/terms)을 따릅니다.
