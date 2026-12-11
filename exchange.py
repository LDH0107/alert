"""미국 달러, 유로, 일본 엔이 각각 몇 원인지 Frankfurter API에서 가져와 출력하는 스크립트"""

from datetime import date

import requests

# Frankfurter API v2 주소 (키 없이 무료로 쓸 수 있습니다)
BASE_URL = "https://api.frankfurter.dev/v2/rate"

# (통화 코드, 한국어 이름, 기준 단위)
# 엔화는 우리나라에서 보통 100엔 기준으로 말하므로 단위를 100으로 둡니다
CURRENCIES = [
    ("USD", "미국 달러", 1),
    ("EUR", "유로", 1),
    ("JPY", "일본 엔", 100),
]


def get_rate(currency):
    """1 currency가 몇 원인지와 기준 날짜를 돌려줍니다."""
    # 예: https://api.frankfurter.dev/v2/rate/USD/KRW
    response = requests.get(f"{BASE_URL}/{currency}/KRW", timeout=10)
    # 요청이 실패하면 여기서 에러를 냅니다
    response.raise_for_status()
    # 응답 예: {"date": "2026-12-11", "base": "USD", "quote": "KRW", "rate": 1322.37}
    data = response.json()
    return data["rate"], data["date"]


def main():
    results = []
    for code, name, unit in CURRENCIES:
        rate, rate_date = get_rate(code)
        # 기준 단위만큼 곱합니다 (엔화는 1엔 환율 × 100)
        results.append((code, name, unit, rate * unit, rate_date))

    # 첫 번째 결과의 날짜를 "12월 11일" 모양으로 바꿉니다
    first_date = date.fromisoformat(results[0][4])
    print(f"{first_date.year}년 {first_date.month}월 {first_date.day}일 기준 환율")
    print("-" * 30)

    for code, name, unit, won, rate_date in results:
        label = f"{unit:,} {code}" if unit > 1 else f"1 {code}"
        line = f"{name} ({label}) = {won:,.2f}원"
        # 혹시 통화마다 기준 날짜가 다르면 따로 표시합니다
        if rate_date != results[0][4]:
            line += f"  ({rate_date} 기준)"
        print(line)


if __name__ == "__main__":
    main()
