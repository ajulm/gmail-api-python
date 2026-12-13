import base64
import email

from main import build_message


def test_build_message():
    raw = build_message("a@x.com", "b@y.com", "Hi", "Body")["raw"]
    msg = email.message_from_bytes(base64.urlsafe_b64decode(raw))
    assert (msg["from"], msg["to"], msg["subject"]) == ("a@x.com", "b@y.com", "Hi")
    assert msg.get_payload(decode=True).decode() == "Body"
