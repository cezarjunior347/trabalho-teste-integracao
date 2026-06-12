import json
import urllib.request
import urllib.error

payload = {
    "id_estacao": 1,
    "temperatura": 35,
}

try:
    req = urllib.request.Request(
        "http://localhost:8001",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(req) as r:
        print("HTTP:", r.status)
        print(r.read().decode())

except urllib.error.HTTPError as e:
    print("HTTP:", e.code)
    print(e.read().decode())
