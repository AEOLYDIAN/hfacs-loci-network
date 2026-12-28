from __future__ import annotations

import argparse
from pathlib import Path

import networkx as nx
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute baseline HFACS network metrics")
    parser.add_argument("--nodes", type=Path, default=Path("data/processed/nodes.csv"))
    parser.add_argument("--edges", type=Path, default=Path("data/processed/edges.csv"))
    args = parser.parse_args()

    nodes_df = pd.read_csv(args.nodes)
    edges_df = pd.read_csv(args.edges)

    G = nx.DiGraph()
    for _, row in nodes_df.iterrows():
        G.add_node(row["id"], weight=row.get("weight", 1), level=row.get("level", ""))
    for _, row in edges_df.iterrows():
        G.add_edge(row["source"], row["target"], weight=row.get("weight", 1))

    w_deg = dict(G.degree(weight="weight"))
    in_deg = dict(G.in_degree())
    pagerank = nx.pagerank(G, weight="weight")
    betweenness = nx.betweenness_centrality(G, weight="weight")

    print(f"Nodes: {G.number_of_nodes()} | Edges: {G.number_of_edges()}")
    print("Top 5 by weighted degree:", sorted(w_deg.items(), key=lambda x: x[1], reverse=True)[:5])
    print("Top 5 by in-degree:", sorted(in_deg.items(), key=lambda x: x[1], reverse=True)[:5])
    print("Top 5 by PageRank:", sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:5])
    print("Top 5 by betweenness:", sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5])


if __name__ == "__main__":
    main()