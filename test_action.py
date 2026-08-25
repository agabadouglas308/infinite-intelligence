import os
import requests

from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("ZUKO_API_KEY")

print("API key loaded:", api_key is not None)

headers = {
    "Authorization": f"Bearer {api_key}",
    "X-Agent-ID": "zuko-001",
}

body = {
    "agent_id": "zuko-001",
    "action": "transfer_money",
    "target": "finance-system",
    "parameters": {
        "amount": 5000,
        "currency": "USD",
    },
}
response = requests.post(
    "http://127.0.0.1:8000/actions/request",
    headers=headers,
    json=body,
)

print("STATUS:", response.status_code)
print("RESPONSE:", response.text)