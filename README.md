# Customer churn: <your name>

DAPT 619 · Fall 2026 homework. Instructions: `class-material/HW_instructions.md` in the course repo.

## How to run

```bash
git clone https://github.com/holmespj2/dapt619-churn-holmes.git
cd dapt619-churn-holmes
conda create -n churn python=3.12
conda activate churn
pip install -r requirements.txt
pytest -v
python src/app.py
```

Expected: the tests in `tests/test_raw_data.py` that check for the problems below **fail** on the raw file (one per issue); every test in `tests/test_cleaning.py` passes.

## 1. Data issues

The raw dataset contains 3,020 records and 15 columns, representing 3,000 unique customers.

| # | Problem | Rows affected | How you found it | What you did about it, and why |
|---|---|---|---|---|
| 1 | Duplicate customer IDs | 40 (20 redundant records) | Used is_duplicated() and compared total and unique records | Removed 20 exact duplicate records to prevent double-counting customers. |
| 2 | Implausible ages | 35 | Tested whether ages were between 18 and 100 | Replaced invalid ages with the median valid age to retain customers and reduce the influence of extreme values. |
| 3 | Negative monthly charges | 4 | Tested for monthly charges below zero | Replaced negative charges with the median nonnegative monthly charge. |
| 4 | Inconsistent contract labels | 40 | Examined unique values and tested approved categories | Standardized month-to-month to Month-to-month to ensure consistent grouping. |
| 5 | Inconsistent payment labels | 31 | Examined unique values and tested approved categories | Removed extra whitespace to prevent duplicate categories. |
| 6 | Missing total charges | 42 | Used null_count() | Estimated missing total charges using monthly charges multiplied by tenure in months. |

### Cleaning results

- Raw dataset: 3,020 rows and 15 columns.
- Cleaned dataset: 3,000 rows and 15 columns.
- Duplicate customer IDs remaining: 0.
- Missing total charges remaining: 0.
- Minimum customer age after cleaning: 18.
- Minimum monthly charge after cleaning: $18.50.
- Contract and payment labels were successfully standardized.

### Assumptions and limitations

The age range of 18 to 100 assumes adult customer accounts. Median imputation preserves customer records but does not recover their actual values. Estimated total charges assume relatively consistent monthly billing throughout customer tenure.

The original raw dataset was preserved without modification.

### Testing results

Ten raw-data test cases and seven cleaning tests were executed. Six raw-data tests failed as expected, identifying the documented data quality issues. Four raw-data tests and all seven cleaning tests passed.

Final `pytest -v` output:

```
============================= test session starts =============================
platform win32 -- Python 3.12.0, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\holme\DAPT619\dapt619-churn-holmes\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\holme\DAPT619\dapt619-churn-holmes
configfile: pyproject.toml
plugins: anyio-4.16.0
collecting ... collected 17 items

tests/test_cleaning.py::test_duplicates_removed PASSED                   [  5%]
tests/test_cleaning.py::test_age_corrected PASSED                        [ 11%]
tests/test_cleaning.py::test_monthly_charges_corrected PASSED            [ 17%]
tests/test_cleaning.py::test_contract_labels_corrected PASSED            [ 23%]
tests/test_cleaning.py::test_payment_labels_corrected PASSED             [ 29%]
tests/test_cleaning.py::test_total_charges_filled PASSED                 [ 35%]
tests/test_cleaning.py::test_input_unchanged PASSED                      [ 41%]
tests/test_raw_data.py::test_churn_is_binary PASSED                      [ 47%]
tests/test_raw_data.py::test_customer_id_unique FAILED                   [ 52%]
tests/test_raw_data.py::test_age_plausible FAILED                        [ 58%]
tests/test_raw_data.py::test_monthly_charges_nonnegative FAILED          [ 64%]
tests/test_raw_data.py::test_category_labels[contract_type-allowed0] FAILED [ 70%]
tests/test_raw_data.py::test_category_labels[payment_method-allowed1] FAILED [ 76%]
tests/test_raw_data.py::test_category_labels[gender-allowed2] PASSED     [ 82%]
tests/test_raw_data.py::test_category_labels[paperless_billing-allowed3] PASSED [ 88%]
tests/test_raw_data.py::test_total_charges_complete FAILED               [ 94%]
tests/test_raw_data.py::test_tenure_nonnegative PASSED                   [100%]

================================== FAILURES ===================================
___________________________ test_customer_id_unique ___________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_customer_id_unique(raw):
        n = raw["customer_id"].is_duplicated().sum()
>       assert n == 0, f"{n} rows share a customer_id"
E       AssertionError: 40 rows share a customer_id
E       assert 40 == 0

tests\test_raw_data.py:18: AssertionError
_____________________________ test_age_plausible ______________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_age_plausible(raw):
        n = (~raw["age"].is_between(18, 100)).sum()
>       assert n == 0, f"{n} rows contain invalid ages"
E       AssertionError: 35 rows contain invalid ages
E       assert 35 == 0

tests\test_raw_data.py:23: AssertionError
______________________ test_monthly_charges_nonnegative _______________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_monthly_charges_nonnegative(raw):
        n = (raw["monthly_charges"] < 0).sum()
>       assert n == 0, f"{n} rows contain negative monthly charges"
E       AssertionError: 4 rows contain negative monthly charges
E       assert 4 == 0

tests\test_raw_data.py:28: AssertionError
________________ test_category_labels[contract_type-allowed0] _________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518
column = 'contract_type', allowed = ['Month-to-month', 'One year', 'Two year']

    @pytest.mark.parametrize("column,allowed", [
        ("contract_type", ["Month-to-month", "One year", "Two year"]),
        ("payment_method", ["Bank transfer", "Credit card", "Electronic check", "Mailed check"]),
        ("gender", ["Male", "Female"]),
        ("paperless_billing", ["Yes", "No"]),
    ])
    def test_category_labels(raw, column, allowed):
        n = (~raw[column].is_in(allowed)).sum()
>       assert n == 0, f"{n} rows contain invalid {column} labels"
E       AssertionError: 40 rows contain invalid contract_type labels
E       assert 40 == 0

tests\test_raw_data.py:39: AssertionError
________________ test_category_labels[payment_method-allowed1] ________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518
column = 'payment_method'
allowed = ['Bank transfer', 'Credit card', 'Electronic check', 'Mailed check']

    @pytest.mark.parametrize("column,allowed", [
        ("contract_type", ["Month-to-month", "One year", "Two year"]),
        ("payment_method", ["Bank transfer", "Credit card", "Electronic check", "Mailed check"]),
        ("gender", ["Male", "Female"]),
        ("paperless_billing", ["Yes", "No"]),
    ])
    def test_category_labels(raw, column, allowed):
        n = (~raw[column].is_in(allowed)).sum()
>       assert n == 0, f"{n} rows contain invalid {column} labels"
E       AssertionError: 31 rows contain invalid payment_method labels
E       assert 31 == 0

tests\test_raw_data.py:39: AssertionError
_________________________ test_total_charges_complete _________________________

raw = shape: (3_020, 15)\n\u250c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u252c\u2500\u2500\u2500\u2500\u2500\u2500\u2500...er       \u2506 1     \u2502\n\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518

    def test_total_charges_complete(raw):
        n = raw["total_charges"].null_count()
>       assert n == 0, f"{n} rows have missing total charges"
E       AssertionError: 42 rows have missing total charges
E       assert 42 == 0

tests\test_raw_data.py:44: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_raw_data.py::test_customer_id_unique - AssertionError: 40 r...
FAILED tests/test_raw_data.py::test_age_plausible - AssertionError: 35 rows c...
FAILED tests/test_raw_data.py::test_monthly_charges_nonnegative - AssertionEr...
FAILED tests/test_raw_data.py::test_category_labels[contract_type-allowed0]
FAILED tests/test_raw_data.py::test_category_labels[payment_method-allowed1]
FAILED tests/test_raw_data.py::test_total_charges_complete - AssertionError: ...
======================== 6 failed, 11 passed in 1.06s =========================
```

## 2. What drives churn?

### Churn rate by contract type

| Contract type | Customers | Churned | Churn rate |
|---|---:|---:|---:|
| Month-to-month | 1,638 | 719 | 43.89% |
| One year | 742 | 110 | 14.82% |
| Two year | 620 | 43 | 6.94% |

Month-to-month customers had the highest churn rate at 43.89%, compared with 14.82% for one-year contracts and 6.94% for two-year contracts. Month-to-month customers were approximately 6.3 times as likely to churn as customers with two-year contracts. The retention team could prioritize outreach to month-to-month customers and evaluate incentives for longer-term contracts.

### My question: How does customer tenure relate to churn?

| Customer tenure | Customers | Churned | Churn rate |
|---|---:|---:|---:|
| 0-12 months | 547 | 279 | 51.01% |
| 13-24 months | 507 | 140 | 27.61% |
| 25-48 months | 973 | 249 | 25.59% |
| 49+ months | 973 | 204 | 20.97% |

Customers within their first 12 months had the highest churn rate at 51.01%, while customers with at least 49 months of tenure had the lowest rate at 20.97%. These findings suggest that early customer engagement, onboarding support, and proactive retention efforts may be valuable during the first year.

These results demonstrate associations rather than causal relationships.

### Lazy query plan

```text
SORT BY [descending: [true]] [col("churn_rate_pct")]
  AGGREGATE[maintain_order: false]
    [len().alias("customers"), col("churn").sum().alias("churned"), ((col("churn").mean() * 100.0)).round().alias("churn_rate_pct")] BY [col("contract_type")]
    FROM
     WITH_COLUMNS:
     [col("contract_type").replace([["month-to-month"], ["Month-to-month"]])]
      simple π 2/2 ["contract_type", "churn"]
        UNIQUE[maintain_order: false, keep_strategy: First] BY Some(["customer_id"])
          simple π 3/3 ["contract_type", "churn", ... 1 other column]
            Csv SCAN [data/raw/churn_raw.csv]
            PROJECT 3/15 COLUMNS
            ESTIMATED ROWS: 2482
```

### What Polars optimized

Polars applied projection pushdown, reading only three of the fifteen available columns: customer_id, contract_type, and churn. This reduces unnecessary data loading and processing. After duplicate customer IDs were removed, only contract_type and churn were needed for the remaining operations.

The lazy query standardized contract labels, grouped customers by contract type, calculated churn rates, and sorted the results in descending order. Execution was deferred until collect() was called.

The lazy query produced the same customer counts and churn rates as the eager analysis, confirming consistency between the two approaches.

## 3. Model comparison

All three models were evaluated using three-fold stratified cross-validation with ROC AUC and a random seed of 314. The cleaned dataset contained 3,000 customers and 26 model features.

| Model | CV AUC (mean ± sd) | Time |
|---|---|---|
| Logistic regression | 0.8316 ± 0.0018 | 0.15 seconds |
| Gradient boosting | 0.8065 ± 0.0036 | 1.52 seconds |
| TabICL | 0.8388 ± 0.0063 | 69.44 seconds |

### Which model I would deploy, and why

I would deploy logistic regression because it provides a strong balance between predictive performance, computational efficiency, consistency, and interpretability. Although TabICL achieved the highest mean AUC of 0.8388, logistic regression achieved a comparable AUC of 0.8316 with a difference of only 0.0072.

Logistic regression also had the lowest standard deviation across the three folds and completed cross-validation substantially faster than the other models. Its interpretability makes it easier to communicate factors associated with customer churn to the retention team.

Customer ID and cancellation reason were excluded from the model features to avoid using identifiers and prevent target leakage. Only categorical variables were one-hot encoded, while numerical variables retained their numerical representation.

One limitation is that median-based data cleaning was performed before cross-validation. Future improvements should estimate replacement values separately within each training fold to reduce potential data leakage.

The selected logistic regression model was fitted on all 3,000 cleaned customer records and saved with its feature columns in `models/churn_model.joblib`.

## 4. App

The interactive Gradio application uses the trained logistic regression model to estimate customer churn probability based on customer demographics, account information, and service characteristics.

### Successful prediction

The example customer has a month-to-month contract, six months of tenure, and monthly charges of $85. The model predicted a churn probability of 91%, indicating a high-risk customer who may benefit from proactive retention efforts.

![Successful churn prediction](screenshots/prediction.png)

### Input validation

The application validates monthly charges before generating a prediction. Entering a negative monthly charge of -$50 produces a clear error message and prevents invalid data from being processed.

![Error message for invalid input](screenshots/error.png)
