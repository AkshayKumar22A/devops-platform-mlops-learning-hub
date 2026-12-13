"""Train Boston house-price regressors and track runs with MLflow."""

import argparse
import os
from pathlib import Path
from typing import Sequence

import joblib
import mlflow
import numpy as np
import pandas as pd
from sklearn.base import RegressorMixin
from sklearn.kernel_ridge import KernelRidge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor


PROJECT_DIR = Path(__file__).resolve().parent
DATA_URL = "https://lib.stat.cmu.edu/datasets/boston"
FEATURE_NAMES = [
    "CRIM",
    "ZN",
    "INDUS",
    "CHAS",
    "NOX",
    "RM",
    "AGE",
    "DIS",
    "RAD",
    "TAX",
    "PTRATIO",
    "B",
    "LSTAT",
]
MODEL_NAMES = ("decision-tree", "kernel-ridge")


def parse_boston_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Reassemble the dataset's two-line records into features and target."""
    values = raw.to_numpy()
    if values.shape[0] % 2:
        raise ValueError("Boston dataset rows must be paired")

    features = np.hstack((values[::2, :], values[1::2, :2]))
    target = values[1::2, 2]
    if features.shape[1] != len(FEATURE_NAMES) or not np.isfinite(features).all():
        raise ValueError("Boston dataset has an invalid feature matrix")
    if not np.isfinite(target).all():
        raise ValueError("Boston dataset has invalid target values")

    return (
        pd.DataFrame(features, columns=FEATURE_NAMES),
        pd.Series(target, name="MEDV"),
    )


def load_boston_data() -> tuple[pd.DataFrame, pd.Series]:
    """Download and parse the historical Boston housing dataset."""
    raw = pd.read_csv(DATA_URL, sep=r"\s+", skiprows=22, header=None)
    return parse_boston_data(raw)


def build_models(random_state: int = 42, alpha: float = 1.0) -> dict[str, RegressorMixin]:
    """Create the Decision Tree and Kernel Ridge branch variants."""
    return {
        "decision-tree": DecisionTreeRegressor(random_state=random_state),
        "kernel-ridge": KernelRidge(alpha=alpha),
    }


def train_and_evaluate(
    features: pd.DataFrame,
    target: pd.Series,
    model_names: Sequence[str] = MODEL_NAMES,
    random_state: int = 42,
    alpha: float = 1.0,
) -> dict[str, tuple[RegressorMixin, dict[str, float]]]:
    """Fit selected regressors on the same deterministic train/test split."""
    available_models = build_models(random_state=random_state, alpha=alpha)
    unknown_models = set(model_names) - available_models.keys()
    if unknown_models:
        raise ValueError(f"Unknown model name(s): {', '.join(sorted(unknown_models))}")

    X_train, X_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=random_state
    )
    results = {}
    for name in model_names:
        model = available_models[name]
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        metrics = {
            "mae": float(mean_absolute_error(y_test, predictions)),
            "mse": float(mean_squared_error(y_test, predictions)),
            "r2": float(r2_score(y_test, predictions)),
        }
        results[name] = (model, metrics)
    return results


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        choices=("both", *MODEL_NAMES),
        default="both",
        help="Model variant to train; the default runs both merged branch variants.",
    )
    parser.add_argument("--random-state", type=int, default=42)
    parser.add_argument("--alpha", type=float, default=1.0)
    args = parser.parse_args(argv)

    features, target = load_boston_data()
    selected_models = MODEL_NAMES if args.model == "both" else (args.model,)
    results = train_and_evaluate(
        features,
        target,
        model_names=selected_models,
        random_state=args.random_state,
        alpha=args.alpha,
    )

    model_dir = PROJECT_DIR / "models"
    model_dir.mkdir(parents=True, exist_ok=True)
    tracking_uri = os.environ.get(
        "MLFLOW_TRACKING_URI", f"sqlite:///{PROJECT_DIR / 'mlflow.db'}"
    )
    mlflow.set_tracking_uri(tracking_uri)
    mlflow.set_experiment("boston-house-prices")

    for name, (model, metrics) in results.items():
        model_path = model_dir / f"{name.replace('-', '_')}.joblib"
        joblib.dump(model, model_path)
        with mlflow.start_run(run_name=name):
            mlflow.log_params(
                {
                    "model": name,
                    "random_state": args.random_state,
                    "test_size": 0.2,
                    "alpha": args.alpha if name == "kernel-ridge" else "not-applicable",
                    "data_source": DATA_URL,
                }
            )
            mlflow.log_metrics(metrics)
            mlflow.log_artifact(str(model_path), artifact_path="models")
        print(f"{name}: {metrics}")
        print(f"Saved model: {model_path}")


if __name__ == "__main__":
    main()
