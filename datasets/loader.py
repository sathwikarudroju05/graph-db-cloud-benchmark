from pathlib import Path

DATASET = Path(__file__).parent / "Wiki-Vote.txt"

def read_dataset():
    edges = []

    with open(DATASET, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue

            source, target = line.strip().split()
            edges.append((source, target))

    return edges


if __name__ == "__main__":
    edges = read_dataset()

    print(f"Total relationships: {len(edges)}")
    print("First 10 relationships:")

    for edge in edges[:10]:
        print(edge)