import requests

URL = "PUT-YOUR-REAL-URL-HERE"

r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
print(r.status_code, r.headers.get("content-type"))
print(r.content[:500])
