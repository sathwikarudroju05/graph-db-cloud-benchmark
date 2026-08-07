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

# Databases Tested

| Database | Deployment |
|---|---|
| CognoDB Cloud | Free Tier |
| Neo4j | Cloud Instance |
| Memgraph | Cloud Free Tier |
| FalkorDB | Cloud Free Tier |

---

# Dataset

Dataset:

SNAP Wiki-Vote Network Dataset

Source:

https://snap.stanford.edu/data/wiki-Vote.html


Dataset size:

| Metric | Value |
|-|-|
| Nodes | 7,115 |
| Relationships | 103,689 |


Relationship type:

```
VOTED
```

Node label:

```
User
```

---

# Benchmark Methodology

All databases were tested with:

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

# Workloads

## Read Queries

1. Count nodes

2. Count relationships

3. Point lookup

4. 1-hop traversal

5. 2-hop traversal

6. 3-hop traversal

7. Indexed lookup

8. Aggregation


## Mixed Workload

Configuration:

```
Clients: 10
Queries: 1000
Read/write workload
```

---

# Results

## Data Loading

| Database | Relationships | Time | Throughput |
|-|-|-|-|
| CognoDB | 103689 | 766.76 sec | 135.23 rel/sec |
| Neo4j | 103689 | 780.96 sec | 132.77 rel/sec |
| Memgraph | 103689 | 1718.30 sec | 60.34 rel/sec |
| FalkorDB | 103689 | Not recorded | - |


---

# Query Latency

## Basic Queries

| Database | Count Users | Count Relationships | Point Lookup | Neighbor Query |
|-|-|-|-|-|
| CognoDB | 1510.41 ms | 290.31 ms | 306.16 ms | 307.27 ms |
| Neo4j | 80.07 ms | 80.62 ms | 80.45 ms | 80.43 ms |
| Memgraph | 2 ms | 50 ms | 3 ms | 2 ms |
| FalkorDB | 61.26 ms | 60.66 ms | 69.91 ms | 63.99 ms |


---

# Full Benchmark Results

## Neo4j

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

## FalkorDB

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

# Resource Information

## CognoDB

```
Tier: Free c0

vCPU: 0.5
RAM: 256 MB
Disk: 1 GB

Memory usage: Not Observable
CPU usage: Not Observable
Storage usage: Not Observable
```

## Memgraph

```
Tier: Free Cloud

vCPU: 0.5
RAM: 256 MB
Disk: 1 GB

Memory usage: Not Observable
CPU usage: Not Observable
Storage usage: Not Observable
```

---

# Analysis

The benchmark shows differences between graph database architectures.

FalkorDB and Neo4j showed lower traversal latency during repeated workloads.

Memgraph provided very fast simple queries but had slower loading throughput.

CognoDB demonstrated comparable ingestion performance with Neo4j under the tested free-tier environment.

Performance differences may be caused by:

- Query engine implementation
- Storage architecture
- Cloud networking
- Free-tier limitations
- Resource throttling



# Reproduce

Install dependencies:

```
pip install -r requirements.txt
```

Create environment variables:

```
cp .env.example .env
```

Run benchmark:

Example:

```
python benchmark/neo4j_benchmark.py
```

---

# Security

Credentials are stored only in environment variables.

No passwords or connection strings are committed.

## Future Work

- Extend the benchmark to additional graph databases.
- Evaluate larger datasets.
- Benchmark across different cloud instance sizes.
- Include memory and CPU utilization comparisons.