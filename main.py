import PyPDF2
import pandas as pd
from transformers import pipeline

# General summarizer for PDFs and messages
general_summarizer = pipeline("summarization", model="Falconsai/text_summarization")

# Email-specific summarizer
email_summarizer = pipeline("summarization", model="wordcab/t5-small-email-summarizer")

def summarize_text(text, doc_type='general'):
    max_chunk = 1000
    text = text[:max_chunk]

    if doc_type == 'email':
        summary = email_summarizer(text, max_length=100, min_length=30, do_sample=False)
    else:
        summary = general_summarizer(text, max_length=150, min_length=40, do_sample=False)
    return summary[0]['summary_text']

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text

def extract_text_from_email(email_text):
    return email_text

def extract_text_from_messages(messages):
    return " ".join(messages)

if __name__ == "__main__":
    # Example PDF summarization
    pdf_text = extract_text_from_pdf("samplee.pdf")
    print("PDF Summary:")
    if pdf_text:
        print(summarize_text(pdf_text))
    else:
        print("No text extracted from PDF.")

    # Example Email summarization
    email_text = """Kochi Metro Rail Limited (KMRL)
Information Circular

Circular No.: KMRL/INF/2025/09
Date: 10 September 2025

Subject: Introduction of Digital Ticketing System in Kochi Metro

Kochi Metro Rail Limited (KMRL) is pleased to inform all passengers and stakeholders that a new digital ticketing system will be introduced from 1st October 2025 across all metro stations.

The key features of this initiative are as follows:

1. QR Code Tickets Passengers can purchase metro tickets through the KMRL mobile app or website and scan the QR code at entry/exit gates.

2. UPI/Wallet Payments seamless digital payments will be enabled for faster transactions.

3. Contactless Smart Cards Rechargeable metro smart cards will continue to be available for regular commuters.

4. Green Initiative  The digital ticketing system is part of KMRs commitment to promote paperless and eco-friendly transport solutions.

All passengers are requested to familiarize themselves with the system before the rollout date. Demonstration kiosks will be set up at major stations for public assistance.

For further information, please contact KMRL Helpdesk at 1800-425-1234 or visit our official website [www.kochimetro.org](https://www.kochimetro.org).

We look forward to your cooperation in making this initiative a success.

Issued by:
Corporate Communications Department
Kochi MetroRailLimited"""
    print("\nEmail Summary:")
    print(summarize_text(extract_text_from_email(email_text), doc_type='email'))

    # Example Messages summarization
    messages = [
        "Hi, are we meeting tomorrow?",
        "Yes, meeting at 10 AM in the conference room.",
        "Great, see you then!"
    ]
    print("\nMessages Summary:")
    print(summarize_text(extract_text_from_messages(messages)))
