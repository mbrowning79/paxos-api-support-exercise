import os
import uuid
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN_URL = os.getenv("PAXOS_TOKEN_URL")
BASE_URL = "https://api.sandbox.paxos.com/v2"

CLIENT_ID = os.getenv("PAXOS_CLIENT_ID")
CLIENT_SECRET = os.getenv("PAXOS_CLIENT_SECRET")
PROFILE_ID = os.getenv("PAXOS_PROFILE_ID")


def get_access_token():
    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": "exchange:write_order exchange:read_order",
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        },
        timeout=30,
    )

    print("Token Status:", response.status_code)
    print("Token Response:", response.text)

    response.raise_for_status()
    return response.json()["access_token"]


def create_order(token):
    url = f"{BASE_URL}/profiles/{PROFILE_ID}/orders"

    payload = {
        "ref_id": str(uuid.uuid4()),
        "side": "BUY",
        "market": "ETHUSD",
        "type": "MARKET",
        "quote_amount": "10.00",
        "metadata": {
            "customer_id": "sandbox-test"
        }
    }

    response = requests.post(
        url,
        json=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        timeout=30,
    )

    print("Create Order Status:", response.status_code)
    print("Create Order Response:", response.text)

    response.raise_for_status()
    return response.json()


def get_order(token, order_id):
    url = f"{BASE_URL}/profiles/{PROFILE_ID}/orders/{order_id}"

    response = requests.get(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        },
        timeout=30,
    )

    print("Get Order Status:", response.status_code)
    print("Get Order Response:", response.text)

    response.raise_for_status()
    return response.json()


def main():
    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError("Missing PAXOS_CLIENT_ID or PAXOS_CLIENT_SECRET")

    if not TOKEN_URL:
        raise ValueError("Missing PAXOS_TOKEN_URL")

    if not PROFILE_ID:
        raise ValueError("Missing PAXOS_PROFILE_ID")

    token = get_access_token()

    created_order = create_order(token)
    order_id = created_order["id"]

    print("\nCreated Order ID:", order_id)

    retrieved_order = get_order(token, order_id)

    print("\n✅ Full sandbox flow successful")
    print("Order ID:", retrieved_order.get("id"))
    print("Status:", retrieved_order.get("status"))
    print("Market:", retrieved_order.get("market"))
    print("Side:", retrieved_order.get("side"))
    print("Type:", retrieved_order.get("type"))
    print("Quote Amount:", retrieved_order.get("quote_amount"))
    print("Amount Filled:", retrieved_order.get("amount_filled"))


if __name__ == "__main__":
    main()