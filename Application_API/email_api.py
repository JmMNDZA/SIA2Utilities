
import os
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from dotenv import load_dotenv


# Locate the main SIA2Utilities directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load environment variables
load_dotenv(BASE_DIR / ".env")


def send_email(recipient, subject, message):

    service_id = os.getenv("EMAILJS_SERVICE_ID")
    template_id = os.getenv("EMAILJS_TEMPLATE_ID")
    public_key = os.getenv("EMAILJS_PUBLIC_KEY")
    private_key = os.getenv("EMAILJS_PRIVATE_KEY")

    # Check credentials
    if not all([
        service_id,
        template_id,
        public_key,
        private_key
    ]):
        return False, "EmailJS credentials are missing from .env."

    # Check required fields
    if not recipient or not subject or not message:
        return False, "Please complete all email fields."

    # EmailJS API endpoint
    url = "https://api.emailjs.com/api/v1.0/email/send"

    # Data sent to EmailJS
    payload = {
        "service_id": service_id,
        "template_id": template_id,
        "user_id": public_key,
        "accessToken": private_key,
        "template_params": {
            "to_email": recipient,
            "subject": subject,
            "message": message
        }
    }

    try:
        data = json.dumps(payload).encode("utf-8")

        request = Request(
            url,
            data=data,
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        with urlopen(request, timeout=20) as response:
            result = response.read().decode("utf-8")

            if response.status == 200:
                return True, "Email successfully sent!"

            return False, f"EmailJS response: {result}"

    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        return False, f"EmailJS error ({error.code}): {details}"

    except URLError as error:
        return False, f"Connection error: {error.reason}"

    except Exception as error:
        return False, f"Email error: {error}"
