# Gmail CLI: Send Email and List Labels with Python (OAuth 2.0)

Small command-line example of the Gmail API: authenticate once with OAuth 2.0, then list labels or send an email.

## Setup

1. In the [Google Cloud Console](https://console.cloud.google.com/), create or pick a project.
2. **APIs & Services → Library**: enable the **Gmail API**.
3. **APIs & Services → OAuth consent screen**: configure it and add yourself as a test user.
4. **APIs & Services → Credentials**: create an **OAuth client ID** of type **Desktop app**, download the JSON and save it as `credentials.json` in this folder.
5. Install (Python 3.9+):

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Usage

The first run opens a browser for consent and saves `token.json`.

```bash
python main.py labels
python main.py send --to someone@example.com --subject "Hi" --body "Hello from Python"
```

`--sender` (or the `GMAIL_SENDER` env var) sets the From address. It defaults to `me`, the authenticated account. Gmail only lets you send as the account itself or one of its configured aliases.

## Tests

```bash
pip install pytest && pytest
```

## Security

- `credentials.json` and `token.json` grant access to your mailbox. They are git-ignored; never commit them.
- The old `token.pickle` format is no longer used (unpickling untrusted files can run code). Delete it and re-authenticate.
- Scopes are `gmail.readonly` + `gmail.send`. If you change `SCOPES`, delete `token.json`.
