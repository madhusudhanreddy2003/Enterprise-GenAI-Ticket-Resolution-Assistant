import pandas as pd
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

df = pd.read_csv(
    "historical_data/historical_tickets.csv"
)

docs = []

for _, row in df.iterrows():

    text = f"""
    Issue: {row['issue']}
    Resolution: {row['resolution']}
    Category: {row['category']}
    Priority: {row['priority']}
    """

    docs.append(
        Document(
            page_content=text
        )
    )

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

db = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="vectordb/ticket_db"
)

print("Ticket Vector DB Created")