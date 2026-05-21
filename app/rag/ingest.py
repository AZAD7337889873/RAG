from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.utils.pdf_loader import load_pdf
from app.utils.json_loader import load_json
from app.database.chroma_db import collection
from app.rag.embeddings import get_embeddings
import uuid

embedding_model = get_embeddings()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

def ingest_pdf(file_path, role):

    docs = load_pdf(file_path)

    chunks = splitter.split_documents(docs)

    for chunk in chunks:

        chunk.metadata["allowed_roles"] = [role]

        embedding = embedding_model.encode(
            chunk.page_content
        ).tolist()

        collection.add(
            ids=[str(uuid.uuid4())],
            documents=[chunk.page_content],
            embeddings=[embedding],
            metadatas=[chunk.metadata]
        )

def ingest_json(file_path, role):

    docs = load_json(file_path)

    chunks = splitter.split_documents(docs)

    for chunk in chunks:

        chunk.metadata["allowed_roles"] = [role]

        embedding = embedding_model.encode(
            chunk.page_content
        ).tolist()

        collection.add(
            ids=[str(uuid.uuid4())],
            documents=[chunk.page_content],
            embeddings=[embedding],
            metadatas=[chunk.metadata]
        )
