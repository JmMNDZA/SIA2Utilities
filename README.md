## External Tools Setup

Go to **Settings → Tools → External Tools**.

Click **+** and fill in the fields below. In every tool, set **Group** to `QT` so they're grouped. PyCharm creates the group the first time you type the name. Leave the other checkboxes at their defaults.

### 1. Convert UI to PY

- **Name:** Convert UI to PY
- **Program:** `$PyInterpreterDirectory$/pyside6-uic`
- **Arguments:** `$FilePath$ -o $FileDir$/ui_$FileNameWithoutExtension$.py`
- **Working directory:** `$FileDir$`

### 2. Open in Designer

Opens the selected `.ui` file.

- **Name:** Open in Designer
- **Program:** `$PyInterpreterDirectory$/pyside6-designer`
- **Arguments:** `$FilePath$`
- **Working directory:** `$FileDir$`

### 3. Convert RSC to PY

For `.qrc` resource files.

- **Name:** Convert RSC to PY
- **Program:** `$PyInterpreterDirectory$/pyside6-rcc`
- **Arguments:** `$FilePath$ -o $ProjectFileDir$/$FileNameWithoutExtension$_rc.py`
- **Working directory:** `$FileDir$`

### 4. Open Designer

Opens Designer blank.

- **Name:** Open Designer
- **Program:** `$PyInterpreterDirectory$/pyside6-designer`
- **Arguments:** *(leave empty)*
- **Working directory:** `$ProjectFileDir$`

> **Note:** After converting UI or RSC to PY, **DO NOT** edit the generated `.py` files. To make changes, open Designer, save the `.ui` or `.qrc` file, then convert it again.

## TinyURL URL Shortener

The URL shortener uses the TinyURL API. Set `TINYURL_API_TOKEN` in the
environment before launching the application. For example, on Linux or macOS:

```sh
export TINYURL_API_TOKEN="your-tinyurl-api-token"
python main.py
```

The token is not stored in the project. If an API token has been shared in a
chat or committed to source control, revoke it and use a newly generated token.

## Google Sign-In

The login screen's Google button opens Google's browser-based sign-in flow. The
first sign-in requires the OAuth client JSON file in the project root, named
`client_secret_185704332223-d3pje4fte0g1p5i1p585e6qj4dcme6v6.apps.googleusercontent.com.json`.
Install the Google client libraries if needed:

```sh
python -m pip install google-auth google-auth-oauthlib google-api-python-client
```

Google sign-in tokens are saved in `token.json`; both files are excluded from
version control. Keep the OAuth client file private, and rotate its client
secret if it has been committed or shared.

## Fake Data Generator

The fake data window fetches user records from Random User and exports the
selected fields as CSV, Excel, or JSON. Install the API and Excel writer
dependencies if needed:

```sh
python -m pip install requests pandas openpyxl
```
