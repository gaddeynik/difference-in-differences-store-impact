from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N_STORES = 300
MONTHS = np.arange(-6, 7)  # -6 ... +6, treatment begins at month 0


def generate_store_panel(seed: int = SEED, n_stores: int = N_STORES) -> pd.DataFrame:
    """
    Create a simulated retail panel for a Difference-in-Differences example.

    Design:
    - Treatment is intentionally non-random.
    - High-sales, high-traffic, larger urban stores are more likely to receive treatment.
    - Pre-treatment trends are similar on average after conditioning on store characteristics.
    - True treatment effect begins at month 0 for treated stores.
    """
    rng = np.random.default_rng(seed)

    store_id = np.arange(1, n_stores + 1)
    region = rng.choice(["South", "West", "Midwest", "Northeast"], size=n_stores, p=[0.35, 0.25, 0.22, 0.18])
    urban = rng.binomial(1, 0.55, size=n_stores)
    sqft = np.clip(rng.normal(52000 + urban * 7000, 9000, size=n_stores), 25000, 90000)
    footfall = np.clip(rng.normal(1000 + urban * 250 + (sqft - 50000) / 120, 180, size=n_stores), 350, None)

    # Store-level latent strength
    quality = rng.normal(0, 1, size=n_stores)
    base_sales = (
        55
        + 0.00055 * sqft
        + 0.018 * footfall
        + 6 * urban
        + 5 * quality
        + rng.normal(0, 5, size=n_stores)
    )

    # Historical monthly trend (shared market direction + modest store-specific variation)
    store_trend = rng.normal(1.5, 0.35, size=n_stores)

    # Non-random treatment assignment based only on PRE-treatment characteristics
    score = (
        0.035 * (base_sales - base_sales.mean())
        + 0.0020 * (footfall - footfall.mean())
        + 0.000025 * (sqft - sqft.mean())
        + 0.55 * urban
        + 0.35 * quality
        + rng.normal(0, 0.7, size=n_stores)
    )
    cutoff = np.quantile(score, 2/3)  # ~100 of 300 treated
    treated = (score >= cutoff).astype(int)

    rows = []
    true_treatment_effect = 10.0  # $10K per month after treatment

    # common macro / seasonality shock that affects everyone
    common_shock = {m: (2.5 if m >= 0 else 0) + 1.2*np.sin((m+6)/2) for m in MONTHS}

    for i in range(n_stores):
        for month in MONTHS:
            post = int(month >= 0)
            sales = (
                base_sales[i]
                + store_trend[i] * month
                + common_shock[month]
                + rng.normal(0, 4.0)
            )
            if treated[i] and post:
                sales += true_treatment_effect

            rows.append({
                "store_id": int(store_id[i]),
                "month": int(month),
                "post": post,
                "treated": int(treated[i]),
                "sales_k": float(max(sales, 5)),
                "footfall": float(footfall[i]),
                "sqft": float(sqft[i]),
                "region": region[i],
                "urban": int(urban[i]),
                "quality_score": float(quality[i]),
                "baseline_sales_k": float(base_sales[i]),
            })

    return pd.DataFrame(rows)


def main():
    repo_root = Path(__file__).resolve().parents[1]
    out = repo_root / "data" / "simulated_store_data.csv"
    df = generate_store_panel()
    df.to_csv(out, index=False)

    treated_n = df.loc[df["month"] == -1, "treated"].sum()
    control_n = (df.loc[df["month"] == -1, "treated"] == 0).sum()
    print(f"Saved {len(df):,} rows to {out}")
    print(f"Treated stores: {treated_n:,}")
    print(f"Control stores: {control_n:,}")


if __name__ == "__main__":
    main()