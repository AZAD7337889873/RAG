def filter_documents_by_role(documents, role):

    filtered_docs = []

    for doc in documents:

        allowed_roles = doc.metadata.get(
            "allowed_roles",
            []
        )

        if role in allowed_roles or "admin" in allowed_roles:
            filtered_docs.append(doc)

    return filtered_docs
