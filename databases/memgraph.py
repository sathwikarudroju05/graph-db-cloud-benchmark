import os
import time
import sys
from pathlib import Path

from dotenv import load_dotenv
from gqlalchemy import Memgraph

sys.path.append(str(Path(__file__).resolve().parent.parent))
from datasets.loader import read_dataset

load_dotenv()

db = Memgraph(
    host="51.102.75.247",
    port=7687,
    username=os.getenv("MEMGRAPH_USERNAME"),
    password=os.getenv("MEMGRAPH_PASSWORD"),
    encrypted=True,
)

edges = read_dataset()

start = time.perf_counter()

batch_size = 100

for start_idx in range(0, len(edges), batch_size):
    batch = edges[start_idx:start_idx + batch_size]

    query = ""

    for idx, (source, target) in enumerate(batch):
        query += f"""
        MERGE (a{idx}:User {{id:{source}}})
        MERGE (b{idx}:User {{id:{target}}})
        MERGE (a{idx})-[:VOTED]->(b{idx})
        """

    db.execute(query)

    loaded = min(start_idx + batch_size, len(edges))
    print(f"Loaded {loaded}/{len(edges)}")

end = time.perf_counter()

print("\n========== LOAD COMPLETE ==========")
print(f"Relationships Loaded : {len(edges)}")
print(f"Total Time           : {end-start:.2f} seconds")
print(f"Relationships/Second : {len(edges)/(end-start):.2f}")