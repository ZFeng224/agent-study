import requests

resp = requests.post(
    "http://127.0.0.1:8000/ask/stream",
    json={"question": "用一句话介绍你自己"},
    stream=True,
    timeout=120,
)
print(resp.status_code)
for chunk in resp.iter_content(chunk_size=None, decode_unicode=True):
    if chunk:
        print(chunk, end="", flush=True)
print()