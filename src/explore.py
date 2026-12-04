"""Part 2: What drives churn?"""

import polars as pl
from cleaning import clean, load_raw

df = clean(load_raw())

# Step 1: Churn rate by contract type
contract_churn = (
    df.group_by("contract_type")
    .agg(
        pl.len().alias("customers"),
        pl.col("churn").sum().alias("churned"),
        (pl.col("churn").mean() * 100)
        .round(2).alias("churn_rate_pct")
    )
    .sort("churn_rate_pct", descending=True)
)

print("\nChurn rate by contract type:")
print(contract_churn)

# Step 2: How does customer tenure relate to churn?
tenure_churn = (
    df.with_columns(
        pl.when(pl.col("tenure_months") <= 12)
        .then(pl.lit("0-12 months"))
        .when(pl.col("tenure_months") <= 24)
        .then(pl.lit("13-24 months"))
        .when(pl.col("tenure_months") <= 48)
        .then(pl.lit("25-48 months"))
        .otherwise(pl.lit("49+ months"))
        .alias("tenure_group")
    )
    .group_by("tenure_group")
    .agg(
        pl.len().alias("customers"),
        pl.col("churn").sum().alias("churned"),
        (pl.col("churn").mean() * 100)
        .round(2).alias("churn_rate_pct")
    )
    .sort("churn_rate_pct", descending=True)
)

print("\nChurn rate by customer tenure:")
print(tenure_churn)

# Step 3: Lazy query
q = (
    pl.scan_csv("data/raw/churn_raw.csv")
    .select("customer_id", "contract_type", "churn")
    .unique(subset=["customer_id"], keep="first")
    .with_columns(
        pl.col("contract_type").replace(
            {"month-to-month": "Month-to-month"}
        )
    )
    .group_by("contract_type")
    .agg(
        pl.len().alias("customers"),
        pl.col("churn").sum().alias("churned"),
        (pl.col("churn").mean() * 100)
        .round(2).alias("churn_rate_pct")
    )
    .sort("churn_rate_pct", descending=True)
)

print("\nLazy query execution plan:")
print(q.explain())

print("\nLazy query results:")
print(q.collect())
