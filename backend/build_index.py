from sentence_transformers import SentenceTransformer
import faiss
import json
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")  # Free local model

with open("profiles.json", "r") as f:
    profiles = json.load(f)

texts = [f"{p['name']} {p['skills']} {p['experience']}" for p in profiles]
vectors = model.encode(texts)

index = faiss.IndexFlatL2(vectors.shape[1])
index.add(np.array(vectors).astype("float32"))

faiss.write_index(index, "profiles.index")

print("Index created successfully!")
