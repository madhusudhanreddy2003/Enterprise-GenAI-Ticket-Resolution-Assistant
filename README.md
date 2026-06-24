# 🚀 Enterprise GenAI Ticket Resolution Assistant

An enterprise-grade AI-powered IT support assistant built using **Flask**, **LangChain**, **Ollama**, **Qwen 2.5**, **ChromaDB**, and **SQLite**.

This project leverages **Retrieval-Augmented Generation (RAG)** to provide intelligent ticket resolution by combining SOP documentation, historical ticket knowledge, and a local Large Language Model (LLM).

---

## 📌 Features

* 🤖 AI-Powered Ticket Resolution
* 🔍 RAG-Based Knowledge Retrieval
* 📚 SOP Knowledge Base Search
* 🗂 Historical Ticket Intelligence
* 🎫 Automated Ticket Creation
* 🚦 Resolution / Pending / Escalation Workflow
* 📊 Admin Dashboard & Analytics
* 📄 PDF Ticket Report Generation
* 🗄 SQLite Ticket Database
* ⚡ ChromaDB Vector Search
* 🔒 100% Local LLM using Ollama

---

## 🏗 System Architecture

## Project Workflow Diagram
![Workflow diagram](<Workflow diagram.png>)
---

## 🛠 Tech Stack

### Backend

* Python
* Flask

### GenAI

* LangChain
* Ollama
* Qwen 2.5
* Nomic Embed Text

### Vector Database

* ChromaDB

### Database

* SQLite

### Reporting

* ReportLab

### Data Processing

* Pandas

---

## 📂 Project Structure

```text
Enterprise_AI_Ticket_Assistant/

├── admin/
│   ├── dashboard.py
│   ├── pdf_generator.py
│   └── ticket_details.py
│
├── database/
│   └── tickets.db
│
├── historical_data/
│   └── historical_tickets.csv
│
├── rag/
│   ├── rag_engine.py
│   ├── ingest.py
│   └── ingest_tickets.py
│
├── sop_docs/
│
├── static/
│   └── css/
│
├── templates/
│   ├── chat.html
│   ├── dashboard.html
│   ├── ticket_details.html
│   └── admin_login.html
│
├── utils/
│   └── ticket_manager.py
│
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/madhusudhanreddy2003/Enterprise-GenAI-Ticket-Resolution-Assistant.git

cd Enterprise_AI_Ticket_Assistant
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🦙 Install Ollama

Download:

https://ollama.com/download

Verify Installation:

```bash
ollama --version
```

---

## 📥 Download Models

### LLM

```bash
ollama pull qwen2.5:3b
```

### Embedding Model

```bash
ollama pull nomic-embed-text
```

Verify:

```bash
ollama list
```

Expected:

```text
qwen2.5:3b
nomic-embed-text
```

---

## 🗄 Create Database

```bash
python database.py
```

Expected Output:

```text
Database Created Successfully
```

---

## 🧠 Build SOP Knowledge Base

```bash
python rag/ingest.py
```

Expected Output:

```text
SOP Vector DB Created
```

---

## 📊 Build Historical Ticket Knowledge Base

```bash
python rag/ingest_tickets.py
```

Expected Output:

```text
Historical Ticket DB Created
```

---

## ▶️ Run Ollama Service

Open a new terminal:

```bash
ollama serve
```

Keep it running.

---

## 🚀 Run Application

```bash
python app.py
```

Expected:

```text
Running on:

http://127.0.0.1:5000
```

---

## 🌐 Application URLs

### User Portal

```text
http://127.0.0.1:5000
```

### Admin Login

```text
http://127.0.0.1:5000/admin/login
```

### Admin Dashboard

```text
http://127.0.0.1:5000/admin/dashboard
```

---

## 🔑 Admin Credentials

```text
Username: admin

Password: admin@123
```

---

## 📄 Sample Workflow

1. User submits an IT issue.
2. Ticket is automatically created.
3. RAG retrieves relevant SOPs and historical tickets.
4. Qwen 2.5 generates a resolution.
5. User marks:

   * Resolved
   * Pending
   * Escalated
6. Ticket status is stored in SQLite.
7. Admin can:

   * Monitor tickets
   * View analytics
   * Generate PDF reports

---

## 📈 Key Capabilities

* Local LLM Deployment
* Enterprise Ticket Lifecycle Management
* RAG-Based IT Support
* SOP Search Engine
* Historical Incident Intelligence
* Automated Ticket Categorization
* Escalation Workflow
* Dashboard Analytics
* PDF Reporting

---

## 🎯 Future Enhancements

* Multi-user Authentication
* Role-Based Access Control (RBAC)
* Email Notifications
* LDAP Integration
* Azure OpenAI Support
* Docker Deployment
* Kubernetes Deployment
* Real-time Ticket Analytics

---

## 👨‍💻 Developed By

**Madhu Sudhan Reddy Kethari**  
🔗 GitHub: https://github.com/madhusudhanreddy2003  
🔗 LinkedIn: https://www.linkedin.com/in/madhu-sudhan-reddy-6a5124327/

---
