import os
import sys
import json
import requests

REST_API_KEY = os.environ["KAKAO_REST_API_KEY"]
REFRESH_TOKEN = os.environ["KAKAO_REFRESH_TOKEN"]
MESSAGE_TEXT = sys.argv[1] if len(sys.argv) > 1 else "매크로 테스트 메시지입니다!"

# 1. Refresh Token으로 새 Access Token 발급
token_url = "https://kakao.com"
token_data = {
    "grant_type": "refresh_token",
    "client_id": REST_API_KEY,
    "refresh_token": REFRESH_TOKEN
}
token_res = requests.post(token_url, data=token_data).json()
access_token = token_res.get("access_token")

if not access_token:
    print("토큰 갱신 실패:", token_res)
    sys.exit(1)

# 2. 나에게 카카오톡 메시지 보내기
send_url = "https://kakao.com"
headers = {"Authorization": f"Bearer {access_token}"}
template = {
    "object_type": "text",
    "text": MESSAGE_TEXT,
    "link": {"web_url": "https://github.com", "mobile_web_url": "https://github.com"}
}
send_res = requests.post(send_url, headers=headers, data={"template_object": json.dumps(template)}).json()
print("발송 결과:", send_res)
