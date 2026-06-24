import os
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

docs = []

folder = "sop_docs"

for file in os.listdir(folder):
    path = os.path.join(folder, file)

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    docs.append(
        Document(
            page_content=text,
            metadata={"source": file}
        )
    )

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

db = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="vectordb/sop_db"
)

print("SOP Vector DB Created")