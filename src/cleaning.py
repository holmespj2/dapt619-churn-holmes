import polars as pl


def load_raw(path="data/raw/churn_raw.csv"):
    return pl.read_csv(path)


def clean(df: pl.DataFrame) -> pl.DataFrame:
    """Return a cleaned copy without modifying the raw data."""

    # Remove exact duplicate records
    df = df.unique(maintain_order=True)

    # Calculate median values using valid observations
    median_age = df.filter(
        pl.col("age").is_between(18, 100)
    )["age"].median()

    median_charge = df.filter(
        pl.col("monthly_charges") >= 0
    )["monthly_charges"].median()

    # Correct invalid ages and monthly charges
    df = df.with_columns(
        pl.when(pl.col("age").is_between(18, 100))
        .then(pl.col("age"))
        .otherwise(median_age)
        .alias("age"),

        pl.when(pl.col("monthly_charges") >= 0)
        .then(pl.col("monthly_charges"))
        .otherwise(median_charge)
        .alias("monthly_charges")
    )

    # Standardize categorical labels
    df = df.with_columns(
        pl.col("contract_type")
        .replace({"month-to-month": "Month-to-month"})
        .alias("contract_type"),

        pl.col("payment_method")
        .str.strip_chars()
        .alias("payment_method")
    )

    # Estimate missing total charges
    df = df.with_columns(
        pl.col("total_charges")
        .fill_null(
            pl.col("monthly_charges") * pl.col("tenure_months")
        )
        .round(2)
        .alias("total_charges")
    )

    return df
