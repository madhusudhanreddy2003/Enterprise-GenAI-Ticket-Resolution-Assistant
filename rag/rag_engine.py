from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

sop_db = Chroma(
    persist_directory="vectordb/sop_db",
    embedding_function=embeddings
)

ticket_db = Chroma(
    persist_directory="vectordb/ticket_db",
    embedding_function=embeddings
)

llm = ChatOllama(
    model="qwen2.5:3b"
)


def get_resolution(query):

    sop_docs = sop_db.similarity_search(query, k=3)

    ticket_docs = ticket_db.similarity_search(query, k=3)

    sop_context = "\n".join(
        [doc.page_content for doc in sop_docs]
    )

    ticket_context = "\n".join(
        [doc.page_content for doc in ticket_docs]
    )

    prompt = f"""
You are an Enterprise Service Desk Assistant.

Use SOPs and Historical Tickets.

User Issue:
{query}

SOP Context:
{sop_context}

Historical Ticket Context:
{ticket_context}

Return EXACTLY:

Category:
Priority:
Resolution Steps:
Ticket Summary:
"""

    response = llm.invoke(prompt)

    return response.content