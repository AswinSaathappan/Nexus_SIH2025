import os
from email import message_from_binary_file

MAILBOX_DIR = "mailbox"

def decode_payload(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                payload = part.get_payload(decode=True)
                charset = part.get_content_charset() or "utf-8"
                return payload.decode(charset, errors="replace")
    else:
        payload = msg.get_payload(decode=True)
        charset = msg.get_content_charset() or "utf-8"
        return payload.decode(charset, errors="replace")
    return ""

def read_local_mailbox():
    if not os.path.exists(MAILBOX_DIR):
        print("Mailbox is empty.")
        return
    files = os.listdir(MAILBOX_DIR)
    if not files:
        print("Mailbox is empty.")
        return
    for filename in sorted(files):
        filepath = os.path.join(MAILBOX_DIR, filename)
        with open(filepath, 'rb') as f:
            msg = message_from_binary_file(f)
            print(f"From: {msg.get('From')}")
            print(f"To: {msg.get('To')}")
            print(f"Subject: {msg.get('Subject')}")
            print("Body:\n", decode_payload(msg))
            print('-' * 40)

if __name__ == "__main__":
    read_local_mailbox()
