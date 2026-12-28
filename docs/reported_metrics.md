# Reported metrics (Pulchowk Campus FYP, Mar 2026)

Summary of the numbers from the final thesis PDF. I lost the original MongoDB dump and full 90-report CSV exports when my laptop was reset, so these are kept here purely for reference.

- **Dataset:** 90 ASN LOC-I accident reports analyzed (the scope section mentions 100 as an initial target).
- **Network size:** 85 unique nodes, 316 directed edges (weighted).
- **Density / connectivity:** Average degree `3.718`, density `0.044`, average path length `2.285`, diameter `5` (calculated with Brandes' algorithm in Gephi).
- **Clustering:** Average clustering coefficient `0.168` (Section 4.2.3.3).
- **Modularity (Louvain):** 11 classes total — 5 multi-node communities and 6 single-node isolates. Note: the body text states `0.329`, while the Gephi parameter summary lists `0.318`.
- **Power-law fit:** Cumulative weighted degree fits `log10(wd) = 0.45 * log10(i) + log10(185.76)` (cumulative unweighted degree exponent is `0.58`).

## Key nodes and edges

- **Highest weighted degree & betweenness:** `PUSCAM6` (Loss of Situational Awareness) — weighted degree `92`, betweenness `443.05`.
- **Highest in-degree & PageRank:** `UAED6` (Poor Decision) — in-degree `28`, PageRank `0.126038`.
- **Strongest edge:** `ORMHR3 -> USIS4` (Training -> Failed to Provide Training), weight `24`.