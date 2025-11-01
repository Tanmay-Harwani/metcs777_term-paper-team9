# Example 1 – PgVector Semantic Search (Phases 1 & 2)

import time
import psycopg2
from sentence_transformers import SentenceTransformer

# Connect to PostgreSQL (pgvector container must be running)
conn = psycopg2.connect(
    dbname="vector_demo",
    user="postgres",
    password="postgres",
    host="localhost",
    port=5432,
)
cur = conn.cursor()

cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
cur.execute("DROP TABLE IF EXISTS docs;")
cur.execute("CREATE TABLE docs (id serial, content text, embedding vector(384));")

model = SentenceTransformer("all-MiniLM-L6-v2")

#  Phase 1: Small dataset - 1,000 vectors
texts = [f"Document number {i}" for i in range(1000)]
vectors = model.encode(texts).tolist()

start = time.perf_counter()
for t, v in zip(texts, vectors):
    v_str = "[" + ",".join(map(str, v)) + "]"
    cur.execute("INSERT INTO docs (content, embedding) VALUES (%s,%s);", (t, v_str))
conn.commit()
insert_time_small = time.perf_counter() - start

# Measure query latency (Phase 1)
query_vec = model.encode(["semantic vector search"])[0].tolist()
q_str = "[" + ",".join(map(str, query_vec)) + "]"
start = time.perf_counter()
cur.execute(
    "SELECT content, embedding <=> %s AS distance "
    "FROM docs ORDER BY distance LIMIT 3;",
    (q_str,),
)
rows = cur.fetchall()
query_latency_small_ms = (time.perf_counter() - start) * 1000

print("\nTop-3 (Phase 1):", rows)
print(f"Phase 1 Insert Time: {insert_time_small:.2f}s | "
      f"Query Latency: {query_latency_small_ms:.2f} ms")

# Reset table for Phase 2 so it measures exactly 10,000
cur.execute("DROP TABLE IF EXISTS docs;")
cur.execute("CREATE TABLE docs (id serial, content text, embedding vector(384));")

# Phase 2: Larger dataset - 10,000 vectors
texts = [f"Large document {i}" for i in range(10000)]
vectors = model.encode(texts).tolist()

start = time.perf_counter()
for t, v in zip(texts, vectors):
    v_str = "[" + ",".join(map(str, v)) + "]"
    cur.execute("INSERT INTO docs (content, embedding) VALUES (%s,%s);", (t, v_str))
conn.commit()
insert_time_large = time.perf_counter() - start

# Measure query latency (Phase 2)
query_vec = model.encode(["semantic vector search"])[0].tolist()
q_str = "[" + ",".join(map(str, query_vec)) + "]"
start = time.perf_counter()
cur.execute(
    "SELECT content, embedding <=> %s AS distance "
    "FROM docs ORDER BY distance LIMIT 3;",
    (q_str,),
)
rows = cur.fetchall()
query_latency_large_ms = (time.perf_counter() - start) * 1000

print("\nTop-3 (Phase 2):", rows)
print(f"Phase 2 Insert Time: {insert_time_large:.2f}s | "
      f"Query Latency: {query_latency_large_ms:.2f} ms")

cur.close()
conn.close()