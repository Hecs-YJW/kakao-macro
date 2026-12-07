import os
import sys
import json
import requests

REST_API_KEY = os.environ["KAKAO_REST_API_KEY"].strip()
REFRESH_TOKEN = os.environ["KAKAO_REFRESH_TOKEN"].strip()
MESSAGE_TEXT = sys.argv[1] if len(sys.argv) > 1 else "매크로 테스트 메시지입니다!"

# 모바일 복사 시 도메인이 깨지지 않도록 조합
s = "https" + ":" + "//"
d_auth = ".".join(["kauth", "kakao", "com"])
d_api = ".".join(["kapi", "kakao", "com"])
d_git = ".".join(["github", "com"])

token_url = s + d_auth + "/oauth/token"
token_data = {
    "grant_type": "refresh_token",
    "client_id": REST_API_KEY,
    "refresh_token": REFRESH_TOKEN
}
res = requests.post(token_url, data=token_data)
print("토큰 응답 상태:", res.status_code)
print("토큰 응답 내용:", res.text)

token_res = res.json()
access_token = token_res.get("access_token")

if not access_token:
    sys.exit(1)

send_url = s + d_api + "/v2/api/talk/memo/default/send"
headers = {"Authorization": f"Bearer {access_token}"}
template = {
    "object_type": "text",
    "text": MESSAGE_TEXT,
    "link": {
        "web_url": s + d_git,
        "mobile_web_url": s + d_git
    }
}
send_res = requests.post(send_url, headers=headers, data={"template_object": json.dumps(template)}).json()
print("발송 결과:", send_res)
