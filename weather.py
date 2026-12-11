"""서울의 현재 날씨를 OpenWeatherMap API에서 가져와 출력하는 스크립트"""

import os

import requests
from dotenv import load_dotenv

# OpenWeatherMap 현재 날씨 API 주소
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# 서울 시청 위치 (위도, 경도)
# 문서에서 도시 이름 검색(q=Seoul)은 더 이상 업데이트되지 않는다고 해서 좌표를 씁니다
SEOUL_LAT = 37.5665
SEOUL_LON = 126.9780


def get_weather(api_key):
    """서울의 현재 날씨 정보를 딕셔너리로 돌려줍니다."""
    params = {
        "lat": SEOUL_LAT,
        "lon": SEOUL_LON,
        "appid": api_key,  # API 키
        "units": "metric",  # 섭씨 온도로 받기
        "lang": "kr",  # 날씨 설명을 한국어로 받기 (ko가 아니라 kr)
    }
    response = requests.get(BASE_URL, params=params, timeout=10)

    # 401은 API 키가 틀렸거나 아직 활성화되지 않은 경우입니다
    if response.status_code == 401:
        raise RuntimeError(
            "API 키가 올바르지 않습니다. 키를 다시 확인해 주세요.\n"
            "(새로 만든 키는 활성화까지 최대 몇 시간 걸릴 수 있어요)"
        )
    # 그 밖의 실패는 여기서 에러를 냅니다
    response.raise_for_status()

    data = response.json()
    return {
        "description": data["weather"][0]["description"],  # 날씨 설명
        "temp": data["main"]["temp"],  # 기온
        "feels_like": data["main"]["feels_like"],  # 체감 온도
        "humidity": data["main"]["humidity"],  # 습도(%)
    }


def main():
    # .env 파일의 값을 환경 변수로 불러옵니다
    load_dotenv()
    api_key = os.getenv("OPENWEATHER_API_KEY")

    # 키가 없으면 안내 문구를 보여 주고 끝냅니다
    if not api_key:
        print("OPENWEATHER_API_KEY가 설정되어 있지 않습니다.")
        print("1. https://openweathermap.org 에 가입해 API 키를 발급받으세요.")
        print("2. 프로젝트 폴더의 .env 파일에 아래 한 줄을 추가하세요.")
        print("   OPENWEATHER_API_KEY=발급받은_키")
        return

    try:
        weather = get_weather(api_key)
    except RuntimeError as error:
        print(error)
        return

    print("서울 현재 날씨")
    print("-" * 20)
    print(f"날씨: {weather['description']}")
    print(f"기온: {weather['temp']:.1f}°C")
    print(f"체감 온도: {weather['feels_like']:.1f}°C")
    print(f"습도: {weather['humidity']}%")


if __name__ == "__main__":
    main()
