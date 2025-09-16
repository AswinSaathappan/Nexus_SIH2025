import os
from email import message_from_binary_file
from main import summarize_text  # Import your existing summarizer function

MAILBOX_DIR = r"smtp\mailbox"  # Use raw string for Windows paths or use os.path.join

def get_latest_email_filename(mailbox_dir):
    try:
        files = [f for f in os.listdir(mailbox_dir) if f.endswith('.eml')]
        if not files:
            return None
        
        files.sort(key=lambda f: os.path.getmtime(os.path.join(mailbox_dir, f)), reverse=True)
        return files[0]
    except Exception as e:
        print(f"Error reading mailbox directory: {e}")
        return None

def extract_text_from_eml_file(filename):
    filepath = os.path.join(MAILBOX_DIR, filename)
    with open(filepath, 'rb') as f:
        msg = message_from_binary_file(f)
        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))
                if content_type == "text/plain" and "attachment" not in content_disposition:
                    charset = part.get_content_charset() or "utf-8"
                    body = part.get_payload(decode=True).decode(charset, errors="ignore")
                    break
        else:
            charset = msg.get_content_charset() or "utf-8"
            body = msg.get_payload(decode=True).decode(charset, errors="ignore")
    return body

if __name__ == "__main__":
    filename = get_latest_email_filename(MAILBOX_DIR)
    if not filename:
        print("No email files found in mailbox.")
    else:
        print(f"Processing latest email file: {filename}")
        email_text = extract_text_from_eml_file(filename)
        summary = summarize_text(email_text, doc_type='email')
        print(summary)
