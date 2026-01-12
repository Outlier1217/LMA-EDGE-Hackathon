🚀 LoanFlow AI – LMA Edge Hackathon Submission

AI-Powered Digital Loan Document Analysis Platform
Category: Digital Loans

LoanFlow AI is a desktop-friendly, AI-powered application that automates the analysis of LMA (Loan Market Association) standard loan documents, enabling banks to reduce legal review time by up to 85% and save €10,800+ per deal.

📌 Problem Statement

European banks typically spend:

€13,500 – €25,000 per loan

3–4 weeks reviewing LMA loan documents manually

Heavy reliance on senior legal and credit officers

This process is:

Slow

Expensive

Repetitive (80–90% clauses are standard LMA boilerplate)

💡 Solution: LoanFlow AI

LoanFlow AI uses Large Language Models + Retrieval + Automation logic to:

Parse large loan documents (500–800 pages)

Identify LMA-standard structures

Generate:

Executive Summary

Credit Committee Analysis

Automation & Commercial Impact Metrics

Provide downloadable PDF reports for internal use

🧠 Core Features

📄 Upload PDF / DOCX / PPTX loan documents

⚡ AI-generated Executive Summary

🏦 AI-generated Credit Committee Analysis

💰 Built-in commercial savings calculation

📥 One-click Download as PDF

🔒 Simple login gate for live demo protection

🖥️ Desktop-first (no sensitive data sent to third-party cloud APIs)

🏗️ Architecture Overview
Frontend (HTML/CSS)
        ↓
Flask Backend (Python)
        ↓
Text Extraction Layer
        ↓
AI Inference Layer
        ↓
PostgreSQL (Storage)

🧰 Tech Stack
Backend

Python 3

Flask

PostgreSQL

psycopg2

AI / ML

Mistral-7B (via Kaggle Notebooks)

Prompt-engineered legal & credit analysis pipelines

Chunking + summarization logic for large documents

Document Processing

pdfplumber – PDF text extraction

python-docx – DOCX parsing

python-pptx – PPTX parsing

Frontend

HTML5

CSS3 (custom UI, no frameworks)

Browser-native PDF download (window.print())

🤖 AI Models Used (Credits)

This project does not train custom models, but responsibly uses open models and platforms:

Mistral-7B
→ Used for legal document summarization and credit analysis
→ Deployed and tested via Kaggle Notebooks

Kaggle Platform

Used for:

Model experimentation

Prompt tuning

Large-context inference testing

Kaggle API used only for model development & notebook versioning

⚠️ No Kaggle API calls are made from the production web app.
The live app runs locally / on VPS for security.

🔐 Security & Privacy Design

No cloud LLM API calls (OpenAI / Anthropic / etc.)

No document data sent to external servers

Desktop-friendly architecture

Simple login gate for demo protection

Suitable for sensitive banking documents

📁 Project Structure
LMA Hackathon/
│
├── app.py                     # Flask application
├── services/
│   ├── extractor.py           # PDF/DOCX/PPTX text extraction
│   ├── kaggle_runner.py       # AI inference logic (local/demo mode)
│
├── templates/
│   ├── index.html             # Upload UI
│   ├── result.html            # Analysis result + PDF download
│
├── requirements.txt
├── README.md
└── venv/

⚙️ How to Run Locally
1️⃣ Create Virtual Environment
python -m venv venv


Activate:

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Configure Database

Create PostgreSQL database:

CREATE DATABASE lma_hackathon;


Create table:

CREATE TABLE loan_documents (
    id SERIAL PRIMARY KEY,
    filename TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    summary TEXT,
    analysis TEXT
);

4️⃣ Run Application
python app.py


Open browser:

http://127.0.0.1:5000

🔑 Demo Login (for live deployment)
Username: LMA_Hackathon
Password: LMA_Hackathon1494
