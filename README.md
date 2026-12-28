# HFACS-Based Directed Causal Network Analysis of LOC-I Aviation Accidents

An undergraduate thesis project from the **Institute of Engineering (IOE), Pulchowk Campus (Tribhuvan University)** investigating human and organizational failure pathways in **Loss of Control In-Flight (LOC-I)** aviation accidents using the **Human Factors Analysis and Classification System (HFACS)** and complex network Theory.

## Overview
- **Dataset:** ~90 Loss of Control In-Flight (LOC-I) aviation accident reports classified under the HFACS framework.
- **Data Pipeline:** Custom classification workflow built with **Flask** and **MongoDB** to categorize contributing factors across HFACS tiers.
- **Network Modeling:** Directed causal networks constructed and analyzed in **Gephi** and Python to quantify node degree distributions, centrality, clustering coefficients, and community structure.

## Repository Structure
```text
hfacs-loci-network/
├── data/
│   └── schema/
│       └── sample_record.json       # Example structured HFACS record
├── docs/
│   ├── figures/                     # Network visualizations & distributions
│   └── reported_metrics.md          # Summary of reported network metrics
└── src/
    ├── extract_network.py           # Network extraction script
    └── metrics_check.py             # Validation checks for graph metrics# hfacs-loci-network
# hfacs-loci-network
