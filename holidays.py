"""2026년 한국 공휴일을 받아 와서 날짜와 한국어 이름을 출력하는 스크립트"""

import requests

# 공휴일 정보를 제공하는 무료 API 주소 (2026년, 한국)
URL = "https://date.nager.at/api/v3/PublicHolidays/2026/KR"


def main():
    # API에 요청을 보내고, 10초 안에 응답이 없으면 포기합니다
    response = requests.get(URL, timeout=10)
    # 요청이 실패하면(예: 404, 500) 여기서 에러를 냅니다
    response.raise_for_status()

    # 응답(JSON)을 파이썬 리스트로 바꿉니다
    holidays = response.json()

    print(f"2026년 한국 공휴일 ({len(holidays)}개)")
    # 공휴일 하나씩 꺼내서 날짜와 한국어 이름(localName)을 출력합니다
    for holiday in holidays:
        print(f"{holiday['date']}  {holiday['localName']}")


if __name__ == "__main__":
    main()
