import os
import requests

API_KEY = os.environ["TOPBUDGET_API_KEY"]  # Get a free key at https://gettopbudget.com

resp = requests.post(
    "https://gettopbudget.com/api/reservations",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "budget_id": "prod-agent",
        "amount": 500,
        "idempotency_key": "run-001",
    },
)
if resp.status_code >= 400:
    raise RuntimeError(f"Blocked by TopBudget: {resp.text}")
print("Funds reserved atomically:", resp.json())
