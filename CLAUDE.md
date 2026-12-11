# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 하세요.
- 코드에는 한국어 주석을 다세요.
- 파이썬 실행은 `uv run`, 패키지 설치는 `uv add`를 사용하세요.
- API 키 같은 비밀 정보는 절대 코드에 쓰지 말고 `.env` 파일에서 읽어 오세요(`python-dotenv`의 `load_dotenv()` 사용).
- `.env` 파일의 내용은 읽거나 출력하지 마세요. 키는 사용자가 직접 넣습니다.
- 커밋 메시지는 한국어로 쓰세요.

## 프로젝트 현황

`uv init --no-package`로 만든 초기 상태의 Python 프로젝트입니다. 아직 실제 코드는 없고 [main.py](main.py)에 기본 `main()`만 있습니다. 패키지로 빌드하지 않는(`--no-package`) 스크립트형 프로젝트이므로 `src/` 레이아웃이나 빌드 설정이 없습니다.

- Python 3.13 (`.python-version`에 고정)
- 의존성: `requests`(HTTP 요청), `python-dotenv`(`.env`에서 환경 변수 로드)

## 명령어

패키지 관리와 실행은 모두 `uv`로 합니다. `pip`이나 `.venv`를 직접 쓰지 마세요.

```bash
uv run main.py          # 실행
uv add <패키지>          # 의존성 추가 (pyproject.toml과 uv.lock을 함께 갱신)
uv add --dev <패키지>    # 개발용 의존성 추가
uv remove <패키지>       # 의존성 제거
uv sync                 # uv.lock 기준으로 .venv 동기화
```

테스트, 린트, 포맷 도구는 아직 설정되어 있지 않습니다.

## 주의사항

- `.gitignore`에 `.env`가 들어 있지 않습니다. `python-dotenv`로 비밀 값을 담은 `.env`를 만들 경우 먼저 `.gitignore`에 추가하세요.
