"""Data quality tests for the raw customer churn dataset."""

import pytest
from cleaning import load_raw


@pytest.fixture(scope="module")
def raw():
    return load_raw()


def test_churn_is_binary(raw):
    assert set(raw["churn"].unique()) <= {0, 1}


def test_customer_id_unique(raw):
    n = raw["customer_id"].is_duplicated().sum()
    assert n == 0, f"{n} rows share a customer_id"


def test_age_plausible(raw):
    n = (~raw["age"].is_between(18, 100)).sum()
    assert n == 0, f"{n} rows contain invalid ages"


def test_monthly_charges_nonnegative(raw):
    n = (raw["monthly_charges"] < 0).sum()
    assert n == 0, f"{n} rows contain negative monthly charges"


@pytest.mark.parametrize("column,allowed", [
    ("contract_type", ["Month-to-month", "One year", "Two year"]),
    ("payment_method", ["Bank transfer", "Credit card", "Electronic check", "Mailed check"]),
    ("gender", ["Male", "Female"]),
    ("paperless_billing", ["Yes", "No"]),
])
def test_category_labels(raw, column, allowed):
    n = (~raw[column].is_in(allowed)).sum()
    assert n == 0, f"{n} rows contain invalid {column} labels"


def test_total_charges_complete(raw):
    n = raw["total_charges"].null_count()
    assert n == 0, f"{n} rows have missing total charges"


def test_tenure_nonnegative(raw):
    n = (raw["tenure_months"] < 0).sum()
    assert n == 0, f"{n} rows contain negative tenure"
