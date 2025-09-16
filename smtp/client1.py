import tkinter as tk
from tkinter import scrolledtext, messagebox
import smtplib
from email.mime.text import MIMEText

def send_local_email(sender, recipient, subject, body):
    smtp_server = "192.168.110.168"
    smtp_port = 1025
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipient
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.sendmail(sender, [recipient], msg.as_string())
        return True
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")
        return False

def on_send_click():
    sender = sender_entry.get()
    recipient = recipient_entry.get()
    subject = subject_entry.get()
    body = body_text.get("1.0", tk.END).strip()
    if not sender or not recipient or not subject or not body:
        messagebox.showwarning("Input Error", "All fields are required.")
        return
    success = send_local_email(sender, recipient, subject, body)
    if success:
        messagebox.showinfo("Success", "Email sent successfully.")
        sender_entry.delete(0, tk.END)
        recipient_entry.delete(0, tk.END)
        subject_entry.delete(0, tk.END)
        body_text.delete("1.0", tk.END)

app = tk.Tk()
app.title("Local SMTP Email Sender")
tk.Label(app, text="Sender:").pack(anchor="w")
sender_entry = tk.Entry(app, width=50)
sender_entry.pack(fill="x")
tk.Label(app, text="Recipient:").pack(anchor="w")
recipient_entry = tk.Entry(app, width=50)
recipient_entry.pack(fill="x")
tk.Label(app, text="Subject:").pack(anchor="w")
subject_entry = tk.Entry(app, width=50)
subject_entry.pack(fill="x")
tk.Label(app, text="Message Body:").pack(anchor="w")
body_text = scrolledtext.ScrolledText(app, width=60, height=15)
body_text.pack(fill="both", expand=True)
send_button = tk.Button(app, text="Send Email", command=on_send_click)
send_button.pack(pady=10)
app.mainloop()
