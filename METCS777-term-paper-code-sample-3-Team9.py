import matplotlib.pyplot as plt
import numpy as np


# Qdrant scalability line charts


sizes = [1000, 5000, 10000, 20000]
qdrant_insert_times = [0.14, 0.59, 1.32, 2.32]  # seconds
qdrant_query_lat = [5.02, 3.96, 3.30, 3.22]     # milliseconds

# Figure 1: Qdrant Insert Time vs Dataset Size
plt.figure(figsize=(6.0, 3.2))
plt.plot(sizes, qdrant_insert_times, "o-", color="tab:blue", label="Insert Time (s)")
plt.title("Qdrant Insert Time vs Dataset Size")
plt.xlabel("Number of Vectors")
plt.ylabel("Insert Time (s)")
plt.grid(True, alpha=0.4)
plt.legend()
plt.tight_layout()
plt.savefig("fig_qdrant_insert_vs_size.png", dpi=200)
plt.show()

# Figure 2: Qdrant Query Latency vs Dataset Size
plt.figure(figsize=(6.0, 3.2))
plt.plot(sizes, qdrant_query_lat, "o-", color="tab:green", label="Query Latency (ms)")
plt.title("Qdrant Query Latency vs Dataset Size")
plt.xlabel("Number of Vectors")
plt.ylabel("Query Latency (ms)")
plt.grid(True, alpha=0.4)
plt.legend()
plt.tight_layout()
plt.savefig("fig_qdrant_latency_vs_size.png", dpi=200)
plt.show()


# Phase comparisons: PgVector vs Qdrant (bars)


systems = ["PgVector", "Qdrant"]

# Phase 1 values (1,000 vectors)
ph1_insert = [0.47, 0.14]     # seconds
ph1_query = [4.07, 6.72]      # milliseconds

# Phase 2 values (10,000 vectors)
ph2_insert = [5.03, 1.32]     # seconds
ph2_query = [4.87, 7.68]      # milliseconds

x = np.arange(len(systems))
bar_w = 0.35

# Figure 3: Phase 1 – Baseline (1,000 vectors)
plt.figure(figsize=(6.0, 3.2))
plt.bar(x - bar_w / 2, ph1_insert, bar_w, label="Insert Time (s)", color="tab:blue")
plt.bar(x + bar_w / 2, ph1_query, bar_w, label="Query Latency (ms)", color="tab:orange")
plt.xticks(x, systems)
plt.title("Phase 1 – Baseline (1,000 vectors)")
plt.xlabel("Database System")

plt.legend()
plt.tight_layout()
plt.savefig("fig_phase1_baseline_bar.png", dpi=200)
plt.show()

# Figure 4: Phase 2 – Larger Dataset (10,000 vectors)
plt.figure(figsize=(6.0, 3.2))
plt.bar(x - bar_w / 2, ph2_insert, bar_w, label="Insert Time (s)", color="tab:blue")
plt.bar(x + bar_w / 2, ph2_query, bar_w, label="Query Latency (ms)", color="tab:orange")
plt.xticks(x, systems)
plt.title("Phase 2 – Larger Dataset (10,000 vectors)")
plt.xlabel("Database System")
plt.legend()
plt.tight_layout()
plt.savefig("fig_phase2_largedataset_bar.png", dpi=200)
plt.show()