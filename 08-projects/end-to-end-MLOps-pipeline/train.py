"""Train the Olivetti faces Decision Tree classifier."""

import argparse
from pathlib import Path
from typing import Sequence

import joblib
from sklearn.datasets import fetch_olivetti_faces
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


PROJECT_DIR = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_DIR / "models" / "savedmodel.joblib"


def load_dataset():
    """Fetch the Olivetti faces data and return flattened images and labels."""
    print("Loading the Olivetti faces dataset...")
    faces = fetch_olivetti_faces()
    print(f"Dataset loaded: {faces.data.shape[0]} images, {faces.target.shape[0]} labels.")
    return faces.data, faces.target


def split_dataset(features, labels, random_state: int = 42):
    """Return a deterministic, stratified 70/30 train/test split."""
    return train_test_split(
        features,
        labels,
        train_size=0.7,
        test_size=0.3,
        random_state=random_state,
        stratify=labels,
    )


def train_model(
    model_path: str | Path = MODEL_PATH,
    random_state: int = 42,
) -> DecisionTreeClassifier:
    features, labels = load_dataset()
    X_train, X_test, y_train, _y_test = split_dataset(
        features, labels, random_state=random_state
    )

    model = DecisionTreeClassifier(random_state=random_state)
    print(f"Training on {X_train.shape[0]} images; held-out set: {X_test.shape[0]}.")
    model.fit(X_train, y_train)

    output_path = Path(model_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_path)
    print(f"Model saved to {output_path}")
    return model


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=MODEL_PATH)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args(argv)
    train_model(args.model, random_state=args.random_state)


if __name__ == "__main__":
    main()
