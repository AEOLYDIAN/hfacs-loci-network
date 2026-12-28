from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path

import pandas as pd

HFACS_ORDER = ["O", "US", "P", "UA"]
HFACS_PREFIXES = {
    "O": "Organizational Influence",
    "US": "Unsafe Supervision",
    "P": "Preconditions for Unsafe Acts",
    "UA": "Unsafe Acts",
}


def get_hfacs_level(node: str) -> str:
    for prefix in ("US", "UA", "P", "O"):
        if node.startswith(prefix):
            return prefix
    return "UNK"


def load_records_from_mongo(uri: str, db_name: str, coll_name: str) -> list[dict]:
    from pymongo import MongoClient

    client = MongoClient(uri)
    col = client[db_name][coll_name]
    return list(col.find({}, {"Code Vector": 1, "Edges": 1, "_id": 0}))


def build_tables(records: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    node_counter: Counter[str] = Counter()
    edge_counter: Counter[tuple[str, str]] = Counter()
    edge_categories: dict[tuple[str, str], str] = {}

    for doc in records:
        codes = doc.get("Code Vector", [])
        node_counter.update(codes)

        for edge in doc.get("Edges", []):
            if not isinstance(edge, (list, tuple)) or len(edge) != 2:
                continue
            a, b = edge
            lvl_a, lvl_b = get_hfacs_level(a), get_hfacs_level(b)
            if "UNK" in (lvl_a, lvl_b):
                continue
            if HFACS_ORDER.index(lvl_a) <= HFACS_ORDER.index(lvl_b):
                src, tgt = a, b
            else:
                src, tgt = b, a
            edge_counter[(src, tgt)] += 1
            edge_categories[(src, tgt)] = f"{get_hfacs_level(src)}-{get_hfacs_level(tgt)}"

    nodes_df = pd.DataFrame(
        [
            {
                "id": node_id,
                "label": node_id,
                "weight": weight,
                "category": HFACS_PREFIXES.get(get_hfacs_level(node_id), "Unknown"),
                "level": get_hfacs_level(node_id),
            }
            for node_id, weight in node_counter.items()
        ]
    )

    edges_df = pd.DataFrame(
        [
            {
                "source": src,
                "target": tgt,
                "weight": weight,
                "category": edge_categories[(src, tgt)],
            }
            for (src, tgt), weight in edge_counter.items()
        ]
    )
    return nodes_df, edges_df


def main() -> None:
    parser = argparse.ArgumentParser(description="Export HFACS nodes.csv and edges.csv")
    parser.add_argument("--input-json", type=Path, help="Optional JSON records file")
    parser.add_argument("--out-dir", type=Path, default=Path("data/processed"))
    args = parser.parse_args()

    if args.input_json:
        raw = json.loads(args.input_json.read_text(encoding="utf-8"))
        records = raw if isinstance(raw, list) else [raw]
    else:
        uri = os.environ.get("MONGO_URI")
        if not uri:
            raise SystemExit("Set MONGO_URI or pass --input-json")
        records = load_records_from_mongo(uri, "HFACS_App", "Report_Records")

    nodes_df, edges_df = build_tables(records)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    nodes_df.to_csv(args.out_dir / "nodes.csv", index=False)
    edges_df.to_csv(args.out_dir / "edges.csv", index=False)
    print(f"Wrote {len(nodes_df)} nodes and {len(edges_df)} edges to {args.out_dir}")


if __name__ == "__main__":
    main()