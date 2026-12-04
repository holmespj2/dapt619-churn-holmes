"""Tests for the customer churn cleaning function."""

import polars as pl
import pytest
from polars.testing import assert_frame_equal
from cleaning import clean


@pytest.fixture
def tiny():
    return pl.DataFrame({
        "customer_id": ["A", "A", "B", "C"],
        "age": [40, 40, 0, 60],
        "monthly_charges": [50.0, 50.0, -20.0, 70.0],
        "tenure_months": [12, 12, 0, 6],
        "total_charges": [600.0, 600.0, None, 420.0],
        "contract_type": [
            "Month-to-month", "Month-to-month",
            "month-to-month", "One year"
        ],
        "payment_method": [
            "Credit card", "Credit card",
            "Electronic check ", "Bank transfer"
        ],
        "churn": [1, 1, 0, 0]
    })


# Test 1: Duplicate records are removed
def test_duplicates_removed(tiny):
    result = clean(tiny)
    assert result.height == 3
    assert result["customer_id"].n_unique() == 3


# Test 2: Invalid ages are corrected
def test_age_corrected(tiny):
    result = clean(tiny)
    assert result["age"].is_between(18, 100).all()
    assert result.filter(
        pl.col("customer_id") == "B"
    )["age"].item() == 50


# Test 3: Negative charges are corrected
def test_monthly_charges_corrected(tiny):
    result = clean(tiny)
    assert (result["monthly_charges"] >= 0).all()
    assert result.filter(
        pl.col("customer_id") == "B"
    )["monthly_charges"].item() == 60.0


# Test 4: Contract labels are standardized
def test_contract_labels_corrected(tiny):
    result = clean(tiny)
    assert "month-to-month" not in result["contract_type"]
    assert "Month-to-month" in result["contract_type"]


# Test 5: Payment labels are standardized
def test_payment_labels_corrected(tiny):
    result = clean(tiny)
    assert "Electronic check " not in result["payment_method"]
    assert "Electronic check" in result["payment_method"]


# Test 6: Missing total charges are filled
def test_total_charges_filled(tiny):
    result = clean(tiny)
    assert result["total_charges"].null_count() == 0
    assert result.filter(
        pl.col("customer_id") == "B"
    )["total_charges"].item() == 0.0


# Test 7: Original data remains unchanged
def test_input_unchanged(tiny):
    original = tiny.clone()
    clean(tiny)
    assert_frame_equal(tiny, original)
