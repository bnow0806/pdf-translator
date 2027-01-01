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
- **AI 기능:** 선택한 글 설명, 요약과 토론, 오토 하이라이트, 퀴즈, 해설 페이지

## 시연

**웹 버전** ([영상으로 보기, 1분 6초](docs/readie-web-demo.mp4))

![웹 버전 시연: 번역, 원문 비교, 설명, 요약, 하이라이트, 라이브러리](docs/readie-web-demo.gif)

**앱 버전** ([영상으로 보기, 55초](docs/readie-app-demo.mp4))

![앱 버전 시연: 전체 화면, 번역, 설명, 요약, 강의 자료 번역](docs/readie-app-demo.gif)

<sub>화면 속 문서는 시연용 예시이고, 번역과 AI 답은 Claude가 쓴 것입니다. 기다리는 시간은 줄였습니다. 웹 버전의 실제 번역은 Chrome이 맡아 문장이 다를 수 있습니다.</sub>

UI·UX 스토리보드: [웹 버전](docs/storyboard-web.pdf) · [앱 버전](docs/storyboard-app.pdf)

## 설정

### AI 기능 켜기

받은 HTML에는 AI 기능이 없습니다. PC에서 쓰려면 로그인된 Claude Code로 직접 빌드합니다. → [방법](docs/guide.md#ai-기능-켜기)

### 앱 만들기

앱 화면은 만든 사람만 열 수 있어 APK를 배포하지 않습니다. 자기 Claude 계정에 한 번 만들어 씁니다. → [방법](docs/guide.md#앱-만들기)

> AI 기능과 앱 버전은 논문 글을 Claude로 보내고, 로그인한 계정의 사용량을 씁니다.

## 더 보기

- [사용 안내](docs/guide.md): 전체 기능, 한계, 빌드, 파일 구조
- [데스크톱 버전](docs/desktop.md): 원본 배치를 살려 번역하는 Windows 앱
- [라이브러리·글꼴 라이선스](book/lib/LICENSES.md)

## 라이선스

개인·사내 사용 목적으로 자유롭게 사용 가능합니다.  
Google 번역 사용 시 [Google 서비스 약관](https://policies.google.com/terms)을 따릅니다.
