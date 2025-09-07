import faiss
import numpy as np
from langchain_community.embeddings import HuggingFaceEmbeddings

def build_index(texts):
    """Convert documents into embeddings and store in FAISS index."""
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Convert each text into vector
    vectors = [embeddings.embed_query(t) for t in texts if t.strip()]

    # Convert list of vectors -> numpy array (float32)
    vectors = np.array(vectors, dtype="float32")

    # Create FAISS index
    dim = vectors.shape[1]   # vector dimension
    index = faiss.IndexFlatL2(dim)
    index.add(vectors)

    return index, embeddings
