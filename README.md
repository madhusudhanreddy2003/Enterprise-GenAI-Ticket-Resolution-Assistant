# Enterprise GenAI Ticket Resolution Assistant

An enterprise-grade AI-powered IT support assistant built using Flask, LangChain, Ollama, ChromaDB, and SQLite.

## Features

* RAG-based ticket resolution
* SOP knowledge base
* Historical ticket retrieval
* Local LLM using Ollama (Qwen 2.5)
* Ticket creation and tracking
* Resolution / Pending / Escalation workflow
* Admin dashboard
* PDF ticket reports
* SQLite database
* ChromaDB vector search

## Tech Stack

* Python
* Flask
* LangChain
* Ollama
* Qwen2.5
* ChromaDB
* SQLite
* ReportLab
* Pandas

## Project Structure

```bash
Enterprise_AI_Ticket_Assistant/

│
├── app.py
├── database.py
├── requirements.txt
│
├── admin/
│   ├── dashboard.py
│   ├── ticket_details.py
│   └── pdf_generator.py
│
├── database/
│   └── tickets.db
│
├── rag/
│   ├── rag_engine.py
│   ├── ingest.py
│   └── ingest_tickets.py
│
├── utils/
│   ├── ticket_manager.py
│   └── classifier.py
│
├── sop_docs/
│
├── historical_data/
│
├── downloads/
│
├── chroma_db/
│
├── ticket_db/
│
├── templates/
│   ├── chat.html
│   ├── dashboard.html
│   ├── admin_login.html
│   ├── ticket_details.html
│   ├── upload_sop.html
│   ├── upload_csv.html
│   └── status.html
│
└── static/
└── css/
├── chat.css
├── dashboard.css
└── ticket.css
```

## Installation

```bash
pip install -r requirements.txt
```

## Run Database

```bash
python database.py
```

## Build SOP Vector DB

```bash
python rag/ingest.py
```

## Build Historical Ticket Vector DB

```bash
python rag/ingest_tickets.py
```

## Run Application

```bash
python app.py
```

## Admin Login

Username: admin

Password: admin@123

## Project Workflow Diagram
![alt text](<Workflow diagram.png>)

## 👨‍💻 Developed By

**Madhu Sudhan Reddy Kethari**  
🔗 GitHub: https://github.com/madhusudhanreddy2003  
🔗 LinkedIn: https://www.linkedin.com/in/madhu-sudhan-reddy-6a5124327/

---