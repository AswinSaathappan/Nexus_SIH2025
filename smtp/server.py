import asyncio
import os
from aiosmtpd.controller import Controller

MAILBOX_DIR = "mailbox"

class FileSaveHandler:
    async def handle_DATA(self, server, session, envelope):
        if not os.path.exists(MAILBOX_DIR):
            os.makedirs(MAILBOX_DIR)
        filename = os.path.join(MAILBOX_DIR, f"email_{len(os.listdir(MAILBOX_DIR))+1}.eml")
        with open(filename, 'wb') as f:
            f.write(envelope.content)
        print(f"Saved email to {filename}")
        return '250 Message accepted for delivery'

if __name__ == "__main__":
    handler = FileSaveHandler()
    controller = Controller(handler, hostname="10.228.70.15", port=1025)
    controller.start()
    print("SMTP Server running on port 1025...")
    try:
        asyncio.get_event_loop().run_forever()
    except KeyboardInterrupt:
        pass
    controller.stop()
