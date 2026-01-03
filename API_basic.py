import requests

# response = requests.get("https://jasonplaceholder.typicode.com")

#전체  html 텍스트 출력 
# print(response.text)
response = requests.get("https://jsonplaceholder.typicode.com/posts/")
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

print(response.json())

import requests
from pprint import pprint

# TMDB API 키 작성
api_key = "bfaeb3d3282b4a89984c861bdbc46bd0"

# API 요청을 위한 기본 URL
base_url = "https://api.themoviedb.org/3"

# 어떤 API를 요청할지 결정하는 url(엔드포인트)
endpoint = "movie/now_playing"

# API 요청에 포함할 추가 정보(파라미터)
params = {
    "language": "ko-KR",
    "api_key": api_key,
}

headers = {"accept": "application/json"}

# API 요청 URL 조합
request_url = f"{base_url}/{endpoint}"

# API 요청 함수 호출
response = requests.get(request_url, params=params, headers=headers)


# 응답 데이터 처리(json -> python)
response_data = response.json()

# 응답 데이터 자료형 출력
print(type(response_data))

# 응답 데이터 출력
pprint(response_data)

#현재 상영중인 영화의 정보만을 추출하기 
pprint(response_data['results'])
print(type(response_data['results']))


print("==현재 상영중인 영화 목록 중 3개의 영화 출력하기==") 
pprint(response_data['results'][:3])

