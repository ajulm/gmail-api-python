import os.path
import pickle

import base64
from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# For read + send access
SCOPES = [
  "https://www.googleapis.com/auth/gmail.readonly",
  "https://www.googleapis.com/auth/gmail.send"
]


def get_credentials():
  creds = None
  if os.path.exists("token.pickle"):
    with open("token.pickle", "rb") as token:
        creds = pickle.load(token)

        print(creds.expired)

  if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(port=0)

    # Save credentials for next run
    with open("token.pickle", "wb") as token:
        pickle.dump(creds, token)

  return creds


def send_message(service, sender, to, subject, body):
    message = MIMEText(body)
    message["to"] = to
    message["from"] = sender
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    message_body = {"raw": raw}

    sent_message = (
        service.users().messages().send(userId="me", body=message_body).execute()
    )
    print(f'Message Id: {sent_message["id"]}')
    return sent_message


if __name__ == "__main__":
    creds = get_credentials()
    service = build("gmail", "v1", credentials=creds)

    send_message(
      service,
      sender="admin@codepros.ai",
      to="ajul@codepros.ai",
      subject="Test Email",
      body="This is a test email sent via Gmail API with token.pickle auth."
    )
