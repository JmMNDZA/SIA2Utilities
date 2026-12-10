import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from google_auth import clear_saved_login


class GoogleAuthLogoutTests(unittest.TestCase):
    def test_clear_saved_login_removes_token_file(self):
        with tempfile.TemporaryDirectory() as directory:
            token_file = Path(directory) / "token.json"
            token_file.write_text("saved token")

            with patch("google_auth.TOKEN_FILE", token_file):
                clear_saved_login()

            self.assertFalse(token_file.exists())

    def test_clear_saved_login_tolerates_missing_token_file(self):
        with tempfile.TemporaryDirectory() as directory:
            token_file = Path(directory) / "token.json"

            with patch("google_auth.TOKEN_FILE", token_file):
                clear_saved_login()

            self.assertFalse(token_file.exists())


if __name__ == "__main__":
    unittest.main()
