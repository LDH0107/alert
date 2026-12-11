# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 하세요.
- 코드에는 한국어 주석을 다세요.
- 파이썬 실행은 `uv run`, 패키지 설치는 `uv add`를 사용하세요.
- API 키 같은 비밀 정보는 절대 코드에 쓰지 말고 `.env` 파일에서 읽어 오세요(`python-dotenv`의 `load_dotenv()` 사용).
- `.env` 파일의 내용은 읽거나 출력하지 마세요. 키는 사용자가 직접 넣습니다.
- 새 환경 변수를 쓰게 되면 `.env.example`에 빈 값과 설명을 함께 추가하세요.
- 커밋 메시지는 한국어로 쓰세요.

## 프로젝트 현황

`uv init --no-package`로 만든 스크립트형 Python 프로젝트입니다. 공개 API에서 정보를 받아 터미널에 출력하는 독립 스크립트들이 있습니다. 패키지로 빌드하지 않으므로 `src/` 레이아웃이나 빌드 설정이 없습니다.

| 파일 | 하는 일 | 사용하는 API | 키 필요 |
|---|---|---|---|
| [weather.py](weather.py) | 서울 현재 날씨(날씨, 기온, 체감 온도, 습도) | OpenWeatherMap (좌표로 조회, `lang=kr`) | `OPENWEATHER_API_KEY` |
| [exchange.py](exchange.py) | 달러·유로·100엔이 몇 원인지 | Frankfurter v2 | 없음 |
| [holidays.py](holidays.py) | 2026년 한국 공휴일 목록 | Nager.Date | 없음 |
| [main.py](main.py) | 아직 기본 `main()`만 있음 (다른 스크립트와 연결되지 않음) | - | - |

공통 패턴:
- 각 스크립트는 `main()` 함수와 `if __name__ == "__main__":`으로 따로 실행됩니다.
- HTTP 요청은 `requests.get(..., timeout=10)` 후 `raise_for_status()`로 실패를 확인합니다.

환경 정보:
- Python 3.13 (`.python-version`에 고정)
- 의존성: `requests`(HTTP 요청), `python-dotenv`(`.env`에서 환경 변수 로드)
- 필요한 환경 변수는 [.env.example](.env.example)에 정리되어 있습니다. `.env`는 `.gitignore`에 들어 있습니다.
- GitHub 원격 저장소: https://github.com/LDH0107/alert (공개 저장소, 브랜치 `master`)

## 명령어

패키지 관리와 실행은 모두 `uv`로 합니다. `pip`이나 `.venv`를 직접 쓰지 마세요.

```bash
uv run weather.py       # 서울 날씨 (.env에 OPENWEATHER_API_KEY 필요)
uv run exchange.py      # 환율
uv run holidays.py      # 공휴일
uv run main.py          # 기본 진입점 (현재는 인사말만 출력)
uv add <패키지>          # 의존성 추가 (pyproject.toml과 uv.lock을 함께 갱신)
uv remove <패키지>       # 의존성 제거
uv sync                 # uv.lock 기준으로 .venv 동기화
```

테스트, 린트, 포맷 도구는 아직 설정되어 있지 않습니다.

## 주의사항

- 공개 저장소이므로 커밋 전에 `.env`나 키가 커밋 대상에 없는지 확인하세요.
- `holidays.py`는 PyPI의 `holidays` 패키지와 이름이 같습니다. 나중에 그 패키지를 설치하거나 다른 파일에서 `import holidays`를 하면 충돌할 수 있습니다.
