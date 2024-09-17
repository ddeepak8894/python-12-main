
import requests
import json


def call_add(x, y):
    url = "http://localhost:5000/add"
    payload = {"num1": 22, "num2": 7}
    headers = {"Content-Type": "application/json"}
    resp = requests.post(url, data=json.dumps(payload), headers=headers)
    if resp.status_code == 200:
        result = resp.json()
        print("result :", result)
        print("result :", result["result"])


call_add(22, 7)

