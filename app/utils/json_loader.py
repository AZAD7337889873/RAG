import json
from langchain_core.documents import Document

def load_json(file_path):

    docs = []

    with open(file_path, "r") as f:
        data = json.load(f)

    for item in data:
        docs.append(
            Document(
                page_content=str(item),
                metadata={
                    "source": file_path
                }
            )
        )

    return docs
