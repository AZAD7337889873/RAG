from fastapi import FastAPI

from app.auth import verify_token
from app.rag.retriever import retrieve_documents
from app.rag.generator import generate_answer

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Enterprise Secure RAG Running"
    }


@app.post("/query")
def query_rag(
    question: str,
    authorization: str
):

    token = authorization.replace("Bearer ", "")

    user = verify_token(token)

    role = user["role"]

    docs = retrieve_documents(
        question,
        role
    )

    answer = generate_answer(
        question,
        docs
    )

    return {
        "role": role,
        "question": question,
        "answer": answer
    }