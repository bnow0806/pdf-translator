<p align="center"><img src="book/icon.svg" width="96" alt="웃고 있는 말풍선 모양의 Readie 아이콘"></p>

<h1 align="center">Readie</h1>

<p align="center"><b>논문을 함께 읽는 친구</b> (read + buddy)<br>영어 PDF를 한국어로 읽고, 모르는 부분을 그 자리에서 물어보세요.</p>

<p align="center"><a href="#시작하기">시작하기</a> · <a href="#주요-기능">주요 기능</a> · <a href="docs/guide.md">사용 안내</a> · <a href="../../releases/latest">다운로드</a></p>

![PC의 웹 버전과 태블릿의 앱 버전](docs/readie-overview.png)

## 시작하기

| | 웹 버전 | 앱 버전 |
|---|---|---|
| 기기 | PC (Chrome 138 이상) | Android 태블릿 |
| 번역 | Chrome 내장 번역, PC 안에서 처리 | 내 Claude 계정 |
| AI 기능 | [직접 켜기](#ai-기능-켜기) | 바로 사용 |
| 시작 | **[pdf-translator.html 받기](../../releases/latest)** | [내 계정에 앱 만들기](#앱-만들기) |

웹 버전은 받은 파일을 Chrome으로 열고 PDF를 끌어다 놓으면 됩니다.

## 주요 기능

- **읽기 좋은 번역:** 두 단 논문을 한 단으로. 그림은 제자리에, 원문은 버튼 하나로
- **발표 자료 번역:** PPT로 만든 PDF는 슬라이드 모양 그대로 글만 한국어로
- **라이브러리:** 폴더·태그·평점·노트로 정리하고 읽던 자리부터 이어서
- **스캔본 인식, PDF 저장**
- **AI 기능:** 선택한 글 설명, 요약과 토론, 오토 하이라이트, 퀴즈, 해설 페이지. 논문, 표준·규격, 강의자료에 맞춰 다르게 풀어 줍니다

## 시연

**웹 버전** ([전체 영상, 2분 14초](docs/readie-web-demo.mp4))

![웹 버전 시연: 번역본 읽기, 글 선택, 설명, 오토 하이라이트](docs/readie-web-tour.gif)

**앱 버전** ([전체 영상, 2분 1초](docs/readie-app-demo.mp4))

![앱 버전 시연: 전체 화면, 강의 자료 번역, 하이라이트](docs/readie-app-tour.gif)

<sub>화면 속 문서는 시연용 예시이고, 번역과 AI 답은 Claude가 쓴 것입니다. 기다리는 시간은 줄였습니다. 웹 버전의 실제 번역은 Chrome이 맡아 문장이 다를 수 있습니다.</sub>

UI·UX 스토리보드: [웹 버전](docs/storyboard-web.pdf) · [앱 버전](docs/storyboard-app.pdf)

## 설정

### AI 기능 켜기

받은 HTML에는 AI 기능이 없습니다. PC에서 쓰려면 로그인된 Claude Code로 직접 빌드합니다. → [방법](docs/guide.md#ai-기능-켜기)

### 앱 만들기

Readie 플러그인을 설치하고 명령어 하나를 실행하면 자기 Claude 계정에 만들어집니다. Claude Pro 이상 요금제가 필요합니다.

1. claude.ai의 [플러그인 설정](https://claude.ai/customize/plugins)에서 **Add → Add marketplace**를 누르고 `bnow0806/pdf-translator`를 넣습니다. 검색창에서는 나오지 않습니다.
2. 목록에 나온 **readie**를 설치합니다.
3. [Claude Code 웹](https://claude.ai/code)에서 새 세션을 열고 `/readie:setup`을 입력합니다.
4. 알려 준 주소를 엽니다. 태블릿에서는 Chrome 메뉴의 **홈 화면에 추가**로 아이콘을 만듭니다.

터미널을 쓴다면 1, 2번 대신 아래 한 줄을 입력하고 Claude Code에서 `/readie:setup`을 실행합니다.

```bash
claude plugin install readie --marketplace bnow0806/pdf-translator
```

![터미널에서 readie 플러그인을 설치한 결과](docs/plugin-terminal.png)

업데이트와 직접 빌드하는 방법은 [사용 안내](docs/guide.md#앱-만들기)에 있습니다.

> AI 기능과 앱 버전은 논문 글을 Claude로 보내고, 로그인한 계정의 사용량을 씁니다.

## 더 보기

- [사용 안내](docs/guide.md): 전체 기능, 한계, 빌드, 파일 구조
- [데스크톱 버전](docs/desktop.md): 원본 배치를 살려 번역하는 Windows 앱
- [라이브러리·글꼴 라이선스](book/lib/LICENSES.md)

## 라이선스

개인·사내 사용 목적으로 자유롭게 사용 가능합니다.  
Google 번역 사용 시 [Google 서비스 약관](https://policies.google.com/terms)을 따릅니다.
