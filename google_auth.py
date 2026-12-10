from pathlib import Path

BASE_DIRECTORY = Path(__file__).resolve().parent
SCOPES = [
    "openid",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
]
TOKEN_FILE = BASE_DIRECTORY / "token.json"
CREDENTIALS_FILE = (
    BASE_DIRECTORY
    / "client_secret_185704332223-d3pje4fte0g1p5i1p585e6qj4dcme6v6.apps.googleusercontent.com.json"
)


def clear_saved_login():
    try:
        TOKEN_FILE.unlink()
    except FileNotFoundError:
        pass


def google_login():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from google_auth_oauthlib.flow import InstalledAppFlow

    creds = None

    # Reuse a previous login if it exists
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # Refresh or run the browser login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0, prompt="select_account")

        with TOKEN_FILE.open("w") as f:
            f.write(creds.to_json())

    return creds


def get_user_info(creds):
    from googleapiclient.discovery import build

    service = build("oauth2", "v2", credentials=creds)
    return service.userinfo().get().execute()   # id, email, name, picture


if __name__ == "__main__":
    creds = google_login()
    user = get_user_info(creds)
    print(f"Logged in as {user['name']} ({user['email']})")