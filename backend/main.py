import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer  # or fastembed depending on your setup

model = SentenceTransformer("all-MiniLM-L6-v2")
import os
BASE_DIR = os.path.dirname(__file__)

with open(os.path.join(BASE_DIR, "profiles.json"), "r") as f:
    profiles = json.load(f)

index = faiss.read_index(os.path.join(BASE_DIR, "profiles.index"))
def search(query, k=3):
    q_vec = model.encode([query])
    D, I = index.search(np.array(q_vec).astype("float32"), k)
    return [profiles[i] for i in I[0]]

if __name__ == "__main__":
    print(search("python machine learning developer"))
