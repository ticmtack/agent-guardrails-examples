import os
import requests

API_KEY = os.environ["TOPAPPROVE_API_KEY"]  # Get a free key at https://topapprove.com

resp = requests.post(
    "https://topapprove.com/api/v1/approvals",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "policy_slug": "outbound-email",
        "idempotency_key": "run-001",
        "action_summary": "Send renewal reminder to 1 customer",
        "risk_level": "low",
        "agent_name": "support-agent",
        "payload": {"to": "customer@example.com", "subject": "Renewal Reminder"},
    },
)
print(resp.status_code, resp.json())
