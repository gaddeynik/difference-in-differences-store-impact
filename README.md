# Difference-in-Differences in Practice

A small, reproducible retail example showing how causal measurement can move from a simple before/after comparison toward a more credible Difference-in-Differences design.

This repository is the companion project for **Causal Analysis — Part 1: Did Our Business Decision Actually Work?**

## What this project demonstrates

The simulated scenario is intentionally realistic:

- A retailer introduces a new store layout.
- Treatment is **not randomly assigned**.
- Higher-volume, higher-traffic, larger urban stores are more likely to receive the intervention.
- We estimate impact in three stages:
  1. Before/after
  2. Naive DiD using all untreated stores
  3. DiD using more comparable matched controls
- We then inspect pre-treatment trends and estimate DiD with regression.

The main idea is simple:

> **The DiD formula is easy. Building a credible counterfactual is the hard part.**

## Repository structure

```text
difference-in-differences-store-impact/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── simulated_store_data.csv
├── notebooks/
│   └── did_store_impact_analysis.ipynb
├── figures/
│   ├── before_after.png
│   ├── did_estimate.png
│   └── parallel_trends.png
└── src/
    └── generate_data.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
pip install -r requirements.txt
```

## Recreate the simulated data

```bash
python src/generate_data.py
```

## Run the analysis

```bash
jupyter notebook notebooks/did_store_impact_analysis.ipynb
```

## Methodology

### 1. Before/after

We first look only at treated stores:

```text
After - Before
```

This is descriptive, but it cannot separate the intervention from seasonality or broader market movement.

### 2. Difference-in-Differences

We compare the change in treated stores against the change in untreated stores:

```text
(Post_Treatment - Pre_Treatment)
-
(Post_Control - Pre_Control)
```

### 3. Better control selection

Treatment is intentionally non-random. The notebook uses simple nearest-neighbor matching based only on pre-treatment store characteristics:

- historical sales
- footfall
- store size
- urban indicator
- quality score

The objective is not to create identical stores. It is to make the untreated comparison group a more believable counterfactual.

### 4. Parallel trends

We inspect whether treated and matched-control stores followed similar trajectories before treatment.

### 5. Regression DiD

Finally, we estimate:

```text
sales ~ treated + post + treated × post
```

The coefficient on `treated × post` is the DiD estimate.

## Important note

The data in this repository are fully simulated and do not represent any real company, store, customer, seller, or business result.

This project is intended for educational purposes only.

## Causal Analysis series

This is Part 1 of a broader series on applied causal analysis.

Planned follow-ups:

- **Part 2:** Selection Bias and Better Controls
- **Part 3:** From Average Effects to Individual Effects
- **Part 4:** Meta-Learners

## License

MIT
