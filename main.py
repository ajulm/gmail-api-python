import argparse
import base64
import os
import sys
from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# read + send access. Changing scopes? delete token.json and re-authenticate.
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
]
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"


def get_credentials():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                sys.exit(f"{CREDENTIALS_FILE} not found. See README step 1.")
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w") as f:
            f.write(creds.to_json())
    return creds


def build_message(sender, to, subject, body):
    message = MIMEText(body)
    message["to"] = to
    message["from"] = sender
    message["subject"] = subject
    return {"raw": base64.urlsafe_b64encode(message.as_bytes()).decode()}


def send_message(service, sender, to, subject, body):
    sent = (
        service.users()
        .messages()
        .send(userId="me", body=build_message(sender, to, subject, body))
        .execute()
    )
    print(f'Message Id: {sent["id"]}')
    return sent


def list_labels(service):
    labels = service.users().labels().list(userId="me").execute().get("labels", [])
    for label in labels:
        print(label["name"])
    return labels


def main():
    parser = argparse.ArgumentParser(description="Gmail API: list labels or send an email.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("labels", help="list Gmail labels")
    send = sub.add_parser("send", help="send an email")
    send.add_argument("--to", required=True)
    send.add_argument("--subject", required=True)
    send.add_argument("--body", required=True)
    send.add_argument(
        "--sender",
        default=os.environ.get("GMAIL_SENDER", "me"),
        help="From address (default: $GMAIL_SENDER, else 'me' = authenticated account)",
    )
    args = parser.parse_args()

    service = build("gmail", "v1", credentials=get_credentials())
    if args.command == "labels":
        list_labels(service)
    else:
        send_message(service, args.sender, args.to, args.subject, args.body)


if __name__ == "__main__":
    main()
