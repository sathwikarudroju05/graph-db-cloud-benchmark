# Graph Database Cloud Benchmark

A reproducible benchmark comparing managed graph database platforms using the same dataset and workloads.

## Objective

This project benchmarks CognoDB Cloud against other graph database platforms to evaluate:

- Query latency
- Traversal performance
- Data loading speed
- Concurrent workload throughput

The goal is not to declare a winner but to provide a fair and reproducible comparison.

---

## Databases Tested

| Database | Deployment |
|----------|------------|
| CognoDB Cloud | Free Tier |
| Neo4j | Cloud Instance |
| Memgraph | Cloud Free Tier |
| FalkorDB | Cloud Free Tier |
---

## Dataset

- **Dataset:** SNAP Wiki-Vote Network Dataset
- **Source:** https://snap.stanford.edu/data/wiki-Vote.html

### Dataset Size

| Metric | Value |
|--------|------:|
| Nodes | 7,115 |
| Relationships | 103,689 |

**Relationship Type**

```text
VOTED
```

**Node Label**

```text
User
```

---

## Benchmark Methodology

All databases were benchmarked under identical conditions:

- Same dataset
- Same logical graph model
- Same client machine
- Warm-up before measurements
- 100 iterations for read workloads


Metrics collected:

- p50 latency
- p95 latency
- Minimum latency
- Maximum latency
- Load throughput
- Concurrent query throughput


---

## Workloads

### Read Queries

1. Count nodes

2. Count relationships

3. Point lookup

4. 1-hop traversal

5. 2-hop traversal

6. 3-hop traversal

7. Indexed lookup

8. Aggregation


### Mixed Workload

Configuration:

```
Clients: 10
Queries: 1000
Read/write workload
```

---

## Results

### Data Loading

| Database | Relationships | Time | Throughput |
|-|-|-|-|
| CognoDB | 103689 | 766.76 sec | 135.23 rel/sec |
| Neo4j | 103689 | 780.96 sec | 132.77 rel/sec |
| Memgraph | 103689 | 1718.30 sec | 60.34 rel/sec |
| FalkorDB | 103689 | Not recorded | - |


---

## Query Latency

### Basic Queries

| Database | Count Users | Count Relationships | Point Lookup | Neighbor Query |
|-|-|-|-|-|
| CognoDB | 1510.41 ms | 290.31 ms | 306.16 ms | 307.27 ms |
| Neo4j | 80.07 ms | 80.62 ms | 80.45 ms | 80.43 ms |
| Memgraph | 2 ms | 50 ms | 3 ms | 2 ms |
| FalkorDB | 61.26 ms | 60.66 ms | 69.91 ms | 63.99 ms |


---

## Full Benchmark Results

### Neo4j

p50 latency:

| Query | Result |
|-|-|
| Count Users | 80.07 ms |
| Count Relationships | 80.62 ms |
| Point Lookup | 80.45 ms |
| 1-Hop | 80.43 ms |
| 2-Hop | 80.22 ms |
| 3-Hop | 80.57 ms |


Mixed workload:

```
Concurrency: 10
Queries: 1000
Throughput: 96.44 queries/sec
```

---

### FalkorDB

p50 latency:

| Query | Result |
|-|-|
| Count Users | 61.26 ms |
| Count Relationships | 60.66 ms |
| Point Lookup | 69.91 ms |
| 1-Hop | 63.99 ms |
| 2-Hop | 60.80 ms |
| 3-Hop | 60.60 ms |


Mixed workload:

```
Concurrency: 10
Queries: 1000
Throughput: 102.67 queries/sec
```

---

## Resource Information

### CognoDB

```
Tier: Free c0

vCPU: 0.5
RAM: 256 MB
Disk: 1 GB

Memory usage: Not Observable
CPU usage: Not Observable
Storage usage: Not Observable
```

### Memgraph

```text
Tier: Free Cloud

vCPU: 0.5
RAM: 256 MB
Disk: 1 GB

Memory usage: Not Observable
CPU usage: Not Observable
Storage usage: Not Observable
```

---


## Analysis

The benchmark highlights performance differences between graph database implementations under free-tier cloud deployments.

- FalkorDB and Neo4j demonstrated consistent traversal performance.
- Memgraph showed very low latency for simple lookup queries but slower data loading throughput.
- CognoDB achieved data loading performance comparable to Neo4j under the tested environment.

Observed performance differences may be influenced by:

- Query engine implementation
- Storage architecture
- Cloud networking
- Free-tier resource limitations
- Background resource throttling



## Reproduce

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file by copying `.env.example` and filling in your database credentials.

Run a benchmark:

```bash
python benchmark/neo4j_benchmark.py
```

---

## Security

- Credentials are stored using environment variables.
- No passwords, API keys, or connection strings are committed to the repository.

## Future Work

- Benchmark additional graph databases.
- Evaluate larger datasets.
- Compare different cloud instance sizes.
- Include CPU and memory utilization metrics.