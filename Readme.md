

Project: Vector Databases for Cloud and Big Data Systems — Architecture, Techniques, and Applications in Modern AI

Authors: Tanmay Nihal Harwani & Saurabh Jayant Dipte



The scripts generate embeddings, run inserts and similarity queries, measure timings, and produce the charts used in the course report.


---

Repo structure 

	/
	├── METCS777-term-paper-code-sample-1-Team9.py   
	├── METCS777-term-paper-code-sample-2-Team9.py   
    ├── METCS777-term-paper-code-sample-3-Team9.py
	├── dataset_1000.pkl
    ├── dataset_5000.pkl 
	├── dataset_10000.pkl
    ├── dataset_20000.pkl 
	└── README.md


---

Quick summary

- Purpose: Compare vector ingestion and query performance for a relational extension (PgVector) vs a dedicated vector store (Qdrant).

- Phases:
	- Phase 1: Baseline (1,000 vectors) — both systems

	- Phase 2: Scaling to 10,000 vectors — both systems 

	- Phase 3: Qdrant scalability (1k → 20k)



---

Requirements

- Docker Desktop (to run PgVector & Qdrant containers)

- Python 3.11 – 3.13

- A virtual environment 

- Python packages:


	pip install sentence-transformers psycopg2-binary qdrant-client numpy matplotlib




---

Setup 

1. Start the database containers:


	# Start PostgreSQL + PgVector container
	docker run --name pgvector \
	  -e POSTGRES_PASSWORD=postgres \
	  -e POSTGRES_USER=postgres \
	  -e POSTGRES_DB=vector_demo \
	  -p 5432:5432 \
	  ankane/pgvector
	
	# Start Qdrant container
	docker run --name qdrant -p 6333:6333 qdrant/qdrant


1. Create and activate a Python virtual environment:


	python3 -m venv venv
	source venv/bin/activate
	pip install sentence-transformers psycopg2-binary qdrant-client numpy matplotlib


---

How to run

1) PgVector  (Phases 1 & 2)


File: METCS777-term-paper-code-sample-1-Team9.py


	# make sure the pgvector container is running
	source venv/bin/activate
	python METCS777-term-paper-code-sample-1-Team9.py

What it does:


- Connects to PostgreSQL (PgVector)

- Inserts 1,000 (Phase 1) and 10,000 (Phase 2) vectors

- Runs a sample semantic query for each phase

- Prints timing results and top results to the console



---

2) Qdrant example (Phases 2 & 3)


File: METCS777-term-paper-code-sample-2-Team9.py


	# make sure the qdrant container is running
	source venv/bin/activate
	python METCS777-term-paper-code-sample-2-Team9.py

What it does:


- Creates Qdrant collections (benchmark and scale_test)

- Uploads vectors in batches (default batch_size=1000)

- Measures insertion time and query latency for:
	- Phase 2 (10k) and

	- Phase 3 (1k, 5k, 10k, 20k)


- Produces and displays the two Qdrant scalability charts and two phase comparison bar charts



---

3) Visualization 


File: METCS777-term-paper-code-sample-3-Team9.py


	python METCS777-term-paper-code-sample-3-Team9.py

This script generates all the relevant graphs and bar charts.

---



