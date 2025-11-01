# Example 2 – Qdrant Scalable Vector Search (Phases 2 & 3)

import time, math
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from sentence_transformers import SentenceTransformer

client = QdrantClient(host="localhost", port=6333)
model = SentenceTransformer("all-MiniLM-L6-v2")

if client.collection_exists("benchmark"):
    client.delete_collection("benchmark")
client.create_collection("benchmark", vectors_config=VectorParams(size=384, distance=Distance.COSINE))

texts = [f"Document {i}" for i in range(10000)]
vectors = model.encode(texts).tolist()
batch_size = 1000

start = time.perf_counter()
for i in range(0, len(vectors), batch_size):
    batch = [
        {"id": idx, "vector": vectors[idx], "payload": {"text": texts[idx]}}
        for idx in range(i, i + batch_size)
    ]
    client.upsert(collection_name="benchmark", points=batch)
insert_time = time.perf_counter() - start
print(f"Phase 2 Batched Insert: {insert_time:.2f}s")

query_vector = model.encode(["vector scalability search"])[0]
start_q = time.perf_counter()
hits = client.query_points(collection_name="benchmark", query=query_vector, limit=3)
print(hits)
print(f"Phase 2 Query Latency: {(time.perf_counter()-start_q)*1000:.2f} ms")

# Phase 3: Scalability 1k – 20k
sizes = [1000, 5000, 10000, 20000]
for size in sizes:
    if client.collection_exists("scale_test"):
        client.delete_collection("scale_test")
    client.create_collection("scale_test", vectors_config=VectorParams(size=384, distance=Distance.COSINE))
    texts = [f"Doc {i}" for i in range(size)]
    vectors = model.encode(texts).tolist()
    s = time.perf_counter()
    for b in range(math.ceil(size/batch_size)):
        start_i = b*batch_size; end_i = min(size, start_i+batch_size)
        batch = [
            {"id": i, "vector": vectors[i], "payload": {"text": texts[i]}}
            for i in range(start_i, end_i)
        ]
        client.upsert("scale_test", points=batch)
    insert_t = time.perf_counter() - s
    qv = model.encode(["semantic retrieval"])[0]
    s_q = time.perf_counter()
    res = client.query_points("scale_test", query=qv, limit=3)
    print(f"{size:>6} → Insert {insert_t:5.2f}s | Query {(time.perf_counter()-s_q)*1000:5.2f}ms")