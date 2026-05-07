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


def get_access_token(scope):
    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": scope,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=30,
    )

    print("\nTOKEN STATUS:", response.status_code)
    print("TOKEN RESPONSE:", response.text)
    response.raise_for_status()
    return response.json()["access_token"]


def print_result(test_name, response):
    print(f"\n=== {test_name} ===")
    print("Status:", response.status_code)
    print("Response:", response.text)


def test_order_not_found(token):
    fake_order_id = str(uuid.uuid4())

    response = requests.get(
        f"{BASE_URL}/profiles/{PROFILE_ID}/orders/{fake_order_id}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )

    print_result("404 OrderNotFound - fake order ID", response)


def test_missing_scope():
    token = get_access_token("funding:read_profile")

    response = requests.post(
        f"{BASE_URL}/profiles/{PROFILE_ID}/orders",
        json={
            "side": "BUY",
            "market": "ETHUSD",
            "type": "MARKET",
            "quote_amount": "10",
        },
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        timeout=30,
    )

    print_result("403 insufficient scopes - wrong token scope", response)


def test_invalid_payload(token):
    response = requests.post(
        f"{BASE_URL}/profiles/{PROFILE_ID}/orders",
        json={
            "side": "BUY",
            "market": "ETHUSD",
            "type": "MARKET",
            "base_amount": "-10",
        },
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        timeout=30,
    )

    print_result("400 Bad Request - invalid amount", response)


def test_notional_too_large(token):
    response = requests.post(
        f"{BASE_URL}/profiles/{PROFILE_ID}/orders",
        json={
            "ref_id": str(uuid.uuid4()),
            "side": "BUY",
            "market": "ETHUSD",
            "type": "MARKET",
            "quote_amount": "999999999",
        },
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        timeout=30,
    )

    print_result("403 Notional/Insufficient Funds - oversized order", response)


def main():
    token = get_access_token("exchange:write_order exchange:read_order")

    test_order_not_found(token)
    test_missing_scope()
    test_invalid_payload(token)
    test_notional_too_large(token)


if __name__ == "__main__":
    main()