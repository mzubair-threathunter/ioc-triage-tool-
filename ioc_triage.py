import csv
import sys
from collections import Counter


def load_blocklist(path):
    with open(path, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def triage(csv_path, blocklist):
    results = Counter()
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            status = "match" if row["indicator"] in blocklist else "no match"
            results[status] += 1
            print(f'{row["indicator"]:<22} {row.get("type", ""):<8} {status}')
    print("\nSummary:", dict(results))


if __name__ == "__main__":
    triage(sys.argv[1], load_blocklist(sys.argv[2]))
