def generate_answer(query, retrieved_docs):

    return {
        "message": "RAG pipeline working successfully",
        "retrieved_docs": retrieved_docs
    }



# from openai import OpenAI
# from app.rag.prompt import SYSTEM_PROMPT
# from app.config import OPENAI_API_KEY

# client = OpenAI(api_key=OPENAI_API_KEY)

# def generate_answer(query, retrieved_docs):

#     context = ""

#     for doc in retrieved_docs["documents"][0]:
#         context += doc + "\n"

#     prompt = f'''
#     {SYSTEM_PROMPT}

#     Context:
#     {context}

#     Question:
#     {query}
#     '''

#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     )

#     return response.choices[0].message.content
