import os
import requests
from dotenv import load_dotenv
from auth import get_access_token

load_dotenv()

BASE_URL = os.getenv("PAXOS_BASE_URL")


def call_read_endpoint():
    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }

    
    url = f"{BASE_URL}/v2/profiles"

    response = requests.get(url, headers=headers, timeout=30)

    print("Status:", response.status_code)
    print("Response:", response.text)

    response.raise_for_status()


if __name__ == "__main__":
    call_read_endpoint()