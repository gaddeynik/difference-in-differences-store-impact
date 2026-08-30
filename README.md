# Difference-in-Differences in Practice

A practical retail example showing how causal measurement can move from a simple before/after comparison toward a more credible Difference-in-Differences design.

This repository accompanies **Causal Analysis — Part 1: Did Our Business Decision Actually Work?**

## Business Problem

A retailer introduces a new store layout in a subset of stores.

Did the layout actually increase sales?

Or would sales have increased anyway because of seasonality, customer traffic, category growth, or broader market conditions?

This project uses fully simulated retail data to explore that question.

> **The DiD formula is easy. Building a credible counterfactual is the hard part.**

## What You'll Learn

- Why before/after comparisons can be misleading
- How Difference-in-Differences works
- Why control selection matters
- How matching can improve the counterfactual
- Why similar levels are not enough
- How to evaluate the Parallel Trends assumption
- How to estimate DiD using regression

## What This Project Demonstrates

The simulated scenario is intentionally realistic:

- A retailer introduces a new store layout.
- Treatment is **not randomly assigned**.
- Higher-volume, higher-traffic, larger urban stores are more likely to receive the intervention.
- We estimate impact in three stages:
  1. Before/after
  2. Naive DiD using all untreated stores
  3. DiD using more comparable matched controls
- We then inspect pre-treatment trends and estimate DiD with regression.

The objective is not to prove that one estimator is always better than another. The goal is to show how each design choice can make the counterfactual more credible.

## Repository Structure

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

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Recreate the Simulated Data

```bash
python src/generate_data.py
```

## Run the Analysis

```bash
jupyter notebook notebooks/did_store_impact_analysis.ipynb
```

## Analysis Walkthrough

### 1. Before/After

We first look only at treated stores:

```text
After - Before
```

This tells us what changed, but it cannot separate the intervention from seasonality, broader market movement, or other factors that changed at the same time.

### 2. Difference-in-Differences

We compare the change in treated stores against the change in untreated stores:

```text
(Post_Treatment - Pre_Treatment)
-
(Post_Control - Pre_Control)
```

This helps remove movement that may have happened even without the intervention.

### 3. Better Control Selection

Treatment is intentionally non-random. The notebook uses simple nearest-neighbor matching based only on pre-treatment store characteristics:

- historical sales
- footfall
- store size
- urban indicator
- quality score

The objective is not to make treatment and control stores identical. It is to make the untreated comparison group a more believable counterfactual.

### 4. Parallel Trends

We inspect whether treated and matched-control stores followed similar trajectories before treatment.

Parallel trends does not require the two groups to have identical levels. What matters is whether they were moving similarly before the intervention.

### 5. Regression-Based DiD

Finally, we estimate:

```text
sales ~ treated + post + treated × post
```

The coefficient on `treated × post` is the Difference-in-Differences estimate.

## A Practical Credibility Checklist

Before trusting a DiD result, I would ask:

- How was treatment assigned?
- Were the controls comparable before treatment?
- Did the groups follow similar pre-treatment trends?
- Were controls and matching variables measured before treatment?
- Is the result driven by a small number of observations?
- Does the magnitude make business sense?

A clean formula does not guarantee a credible causal estimate. The design and validation around the estimate matter just as much.

## Important Note

The data in this repository are fully simulated and do not represent any real company, store, customer, seller, or business result.

This project is intended for educational purposes only.

## Companion Medium Article

**Causal Analysis — Part 1: Did Our Business Decision Actually Work?**

Medium link: **Coming soon**

## Causal Analysis Series

This is Part 1 of a broader series on applied causal analysis.

Planned follow-ups:

- **Part 2:** Selection Bias and Better Controls
- **Part 3:** From Average Effects to Individual Effects
- **Part 4:** Meta-Learners

## License

MIT
