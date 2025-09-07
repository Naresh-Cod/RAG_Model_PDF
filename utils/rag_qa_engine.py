import google.generativeai as genai
from utils.index_builder import build_index
import numpy as np

def rag_query(user_query, docs):
    """Retrieve relevant context & ask Gemini for answer."""
    # Step 1: Build FAISS Index
    index, embeddings = build_index(docs)

    # Step 2: Embed query
    query_vec = np.array([embeddings.embed_query(user_query)], dtype="float32")

    # Step 3: Search
    D, I = index.search(query_vec, k=3)

    # Step 4: Collect context
    context = "\n".join([docs[i] for i in I[0] if i < len(docs)])

    # Step 5: Ask Gemini
    response = genai.GenerativeModel("models/gemini-2.0-flash").generate_content(
        f"Answer the question based on context:\n{context}\n\nQuestion: {user_query}"
    )
    return response.text
