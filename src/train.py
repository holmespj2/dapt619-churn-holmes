"""Part 3: Compare three models using cross-validated AUC."""

import time
import joblib

from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from tabicl import TabICLClassifier
from cleaning import clean, load_raw

SEED = 314

df = clean(load_raw())

# Step 1: Prepare features and target
X = (
    df.drop(["customer_id", "churn", "cancellation_reason"])
    .to_dummies(columns=["gender", "contract_type", "payment_method", "paperless_billing", "internet_service", "phone_service", "online_security", "tech_support"])
    .to_pandas()
    .fillna(0)
)

y = df["churn"].to_numpy()

print("Feature dimensions:", X.shape)
print("Target dimensions:", y.shape)

# Step 2: Stratified cross-validation
cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=SEED
)

# Step 3: Compare models
models = {
    "Logistic regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(
            max_iter=2000,
            random_state=SEED
        )
    ),
    "Gradient boosting": HistGradientBoostingClassifier(
        random_state=SEED
    ),
    "TabICL": TabICLClassifier(
        random_state=SEED
    )
}

results = {}

for name, model in models.items():
    print(f"\nTraining {name}...", flush=True)

    start = time.perf_counter()

    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="roc_auc",
        n_jobs=1,
        error_score="raise"
    )

    elapsed = time.perf_counter() - start

    results[name] = {
        "mean_auc": scores.mean(),
        "std_auc": scores.std(),
        "time": elapsed
    }

    print(f"Mean AUC: {scores.mean():.4f}")
    print(f"Standard deviation: {scores.std():.4f}")
    print(f"Time: {elapsed:.2f} seconds")

print("\nMODEL COMPARISON")

for name, result in results.items():
    print(
        f"{name}: "
        f"{result['mean_auc']:.4f} +/- "
        f"{result['std_auc']:.4f} | "
        f"{result['time']:.2f} seconds"
    )

# Step 4: Fit and save the selected deployment model
selected_model = models["Logistic regression"]
selected_model.fit(X, y)

joblib.dump(
    {
        "model": selected_model,
        "columns": list(X.columns)
    },
    "models/churn_model.joblib"
)

print("\nSelected model: Logistic regression")
print("Model saved to models/churn_model.joblib")
