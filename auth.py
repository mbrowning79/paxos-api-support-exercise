import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN_URL = os.getenv("PAXOS_TOKEN_URL")
CLIENT_ID = os.getenv("PAXOS_CLIENT_ID")
CLIENT_SECRET = os.getenv("PAXOS_CLIENT_SECRET")


def get_access_token():
    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "scope": "funding:read_profile",
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        },
        timeout=30,
    )

    if response.status_code != 200:
        print("Authentication failed")
        print("Status:", response.status_code)
        print("Response:", response.text)
        response.raise_for_status()

    token = response.json().get("access_token")

    if not token:
        raise RuntimeError("No access_token returned in OAuth response")

    return token


if __name__ == "__main__":
    token = get_access_token()
    print("Authentication successful")
    print("Token received:", token[:10] + "...")