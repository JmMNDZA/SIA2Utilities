import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


class TinyUrlError(Exception):
    """Raised when TinyURL cannot create a short link."""


def create_tinyurl(long_url: str, api_token: str) -> str:
    parsed_url = urlsplit(long_url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        raise ValueError("Enter a valid URL beginning with http:// or https://.")

    if not api_token:
        raise ValueError("Set the TINYURL_API_TOKEN environment variable.")

    request = Request(
        "https://api.tinyurl.com/create",
        data=json.dumps(
            {"url": long_url, "domain": "tinyurl.com"}
        ).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=10) as response:
            response_data = json.loads(response.read())
    except HTTPError as error:
        raise TinyUrlError(
            f"TinyURL returned an HTTP {error.code} error."
        ) from error
    except (URLError, OSError) as error:
        raise TinyUrlError(f"Could not connect to TinyURL: {error}") from error
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise TinyUrlError("TinyURL returned an invalid response.") from error

    if not isinstance(response_data, dict):
        raise TinyUrlError("TinyURL returned an invalid response.")

    data = response_data.get("data")
    if not isinstance(data, dict):
        raise TinyUrlError("TinyURL response did not contain a short URL.")

    short_url = data.get("tiny_url")
    if not isinstance(short_url, str) or not short_url:
        raise TinyUrlError("TinyURL response did not contain a short URL.")

    return short_url
