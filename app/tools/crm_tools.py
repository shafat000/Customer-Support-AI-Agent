import os
import requests

CRM_BASE_URL = os.getenv("CRM_BASE_URL", "")
CRM_API_KEY = os.getenv("CRM_API_KEY", "")

# Mock customer database — replace with real CRM API calls
MOCK_CRM = {
    "C001": {"name": "Alice Johnson", "plan": "Premium", "account_status": "active", "open_tickets": 1},
    "C002": {"name": "Bob Smith",     "plan": "Basic",   "account_status": "suspended", "open_tickets": 3},
}


def get_customer_profile(customer_id: str) -> dict:
    """Fetch customer profile from CRM."""
    if CRM_BASE_URL:
        resp = requests.get(
            f"{CRM_BASE_URL}/customers/{customer_id}",
            headers={"Authorization": f"Bearer {CRM_API_KEY}"},
            timeout=5,
        )
        if resp.ok:
            return resp.json()
    return MOCK_CRM.get(customer_id, {"name": "Valued Customer", "plan": "Unknown", "account_status": "unknown", "open_tickets": 0})


def log_interaction(customer_id: str, intent: str, resolution: str):
    """Log resolved interaction back to CRM."""
    if CRM_BASE_URL:
        requests.post(
            f"{CRM_BASE_URL}/interactions",
            json={"customer_id": customer_id, "intent": intent, "resolution": resolution},
            headers={"Authorization": f"Bearer {CRM_API_KEY}"},
            timeout=5,
        )
    # Silently skip if no CRM configured
