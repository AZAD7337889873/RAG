from app.database.chroma_db import collection
from app.rag.embeddings import get_embeddings

embedding_model = get_embeddings()

def retrieve_documents(query, role):

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5,
        where={
            "allowed_roles": role
        }
    )

    return results
