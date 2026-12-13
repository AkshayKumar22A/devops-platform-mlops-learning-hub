"""Evaluate the saved face classifier on the deterministic held-out split."""

import argparse
from pathlib import Path
from typing import Sequence

import joblib
from sklearn.metrics import accuracy_score, classification_report

from train import MODEL_PATH, load_dataset, split_dataset


def evaluate_model(
    model_path: str | Path = MODEL_PATH,
    random_state: int = 42,
) -> float:
    path = Path(model_path)
    if not path.is_file():
        raise FileNotFoundError(f"Model not found at {path}; run train.py first.")

    features, labels = load_dataset()
    _, X_test, _, y_test = split_dataset(
        features, labels, random_state=random_state
    )
    model = joblib.load(path)
    predictions = model.predict(X_test)
    accuracy = float(accuracy_score(y_test, predictions))
    print(classification_report(y_test, predictions, zero_division=0))
    print(f"Test accuracy: {accuracy * 100:.2f}%")
    return accuracy


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=MODEL_PATH)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args(argv)
    evaluate_model(args.model, random_state=args.random_state)


if __name__ == "__main__":
    main()
