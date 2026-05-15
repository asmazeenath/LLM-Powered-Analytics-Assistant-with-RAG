import pickle
import os
import numpy as np
import sys
import faiss
from sentence_transformers import SentenceTransformer
#from llm.sentiment import analyze_sentiment
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
# 🔥 config values
FAISS_INDEX_PATH = "rag/vectorstore/faiss.index"
FAISS_METADATA_PATH = "rag/vectorstore/metadata.pkl"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K_RESULT = 5


# -------------------------------
# LOAD DATA
# -------------------------------
def load_vector_data():
    index = faiss.read_index(FAISS_INDEX_PATH)

    with open(FAISS_METADATA_PATH, "rb") as f:
        metadata = pickle.load(f)

    # 🔥 documents stored separately
    with open("rag/vectorstore/documents.pkl", "rb") as f:
        documents = pickle.load(f)

    return index, documents, metadata


# -------------------------------
# RETRIEVE
# -------------------------------
model = SentenceTransformer(EMBEDDING_MODEL)

def retrieve(query, top_k=TOP_K_RESULT):
    index, documents, metadatas = load_vector_data()

    # 🔥 encode query
    query_embedding = model.encode([query]).astype("float32")

    # 🔥 normalize
    faiss.normalize_L2(query_embedding)

    # 🔍 search
    scores, indices = index.search(query_embedding, top_k)
    texts = [documents[idx] for idx in indices[0] if idx != -1]
    retrieved = []
    i = 0
   # sentiments=analyze_sentiment(texts)
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        retrieved.append({
            "text": documents[idx],
            "metadata": metadatas[idx],
            "score": round(float(score), 4),              # similarity
            #"sentiment": sentiments[i]        # optional
        })

    return retrieved

#testing
if __name__ == "__main__":
    query = "late delivery"

    results = retrieve(query)

    for r in results:
        print("\n🔹 Text:", r["text"])
        print("🔸 Metadata:", r["metadata"])
        print("⭐ Score:", r["score"])