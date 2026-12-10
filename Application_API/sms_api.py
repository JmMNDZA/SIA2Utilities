
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


# Locate the main SIA2Utilities folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Load API credentials
load_dotenv(BASE_DIR / ".env")

UNISMS_API_URL = "https://unismsapi.com/api/sms"
SENDER_ID = "Unisoft"


def send_sms(recipient, message):

    api_key = os.getenv("UNISMS_API_KEY")

    if not api_key:
        return False, "UniSMS API key is missing from .env."

    if not recipient or not message:
        return False, "Recipient and message are required."

    recipient = recipient.strip()
    message = message.strip()

    if len(message) > 670:
        return False, "Message must not exceed 670 characters."

    # Convert Philippine mobile number to international format
    if recipient.startswith("09") and len(recipient) == 11:
        recipient = "+63" + recipient[1:]

    if not recipient.startswith("+639"):
        return False, "Please enter a valid Philippine mobile number."

    payload = {
        "recipient": recipient,
        "content": message,
        "sender_id": SENDER_ID
    }

    try:
        response = requests.post(
            UNISMS_API_URL,
            json=payload,
            auth=(api_key, ""),
            headers={"Content-Type": "application/json"},
            timeout=20
        )

        if response.status_code not in (200, 201):
            try:
                error_data = response.json()
            except ValueError:
                error_data = response.text

            return False, f"UniSMS error ({response.status_code}): {error_data}"

        data = response.json()
        sms_data = data.get("message", {})

        reference_id = sms_data.get("reference_id", "Unavailable")
        status = sms_data.get("status", "pending")

        return True, (
            f"SMS accepted by UniSMS!\n"
            f"Recipient: {recipient}\n"
            f"Status: {status}\n"
            f"Reference ID: {reference_id}"
        )

    except requests.exceptions.RequestException as error:
        return False, f"Connection error: {error}"
