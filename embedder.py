import pandas as pd
from tqdm import tqdm
import os
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from rag.config import (DATA_DIR ,LLM_DIR , SRC_DIR  , SQL_DIR ,EMBEDDING_MODEL , FAISS_COLLECTION_NAME , CHUNK_SIZE , CHUNK_OVERLAP)


#merge 8 tables
#build chunks documents
def chunk_text(text, chunk_size=200, overlap=20):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))

    return chunks


def ingest_to_faiss(documents, save_dir="rag/vectorstore"):
    

    # 🔥 create folder
    os.makedirs(save_dir, exist_ok=True)

    print("🔄 Loading model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    print("🔄 Creating embeddings...")
    embeddings = model.encode(documents, show_progress_bar=True)
    embeddings = np.array(embeddings).astype("float32")

    # 🔥 normalize
    faiss.normalize_L2(embeddings)

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    # 🔥 create metadata (IMPORTANT)
    metadata = []

    for i, doc in enumerate(documents):
        metadata.append({
            "id": i,
            "text": doc
        })

    # 🔥 save everything
    faiss.write_index(index, f"{save_dir}/faiss.index")

    with open(f"{save_dir}/documents.pkl", "wb") as f:
        pickle.dump(documents, f)

    with open(f"{save_dir}/metadata.pkl", "wb") as f:
        pickle.dump(metadata, f)

    print("✅ FAISS + metadata saved")

    return index, documents, metadata

if __name__ == "__main__":
    docs = ["test review", "bad delivery"]

    index, documents, metadata = ingest_to_faiss(docs)

    print("🔥 Done successfully")  