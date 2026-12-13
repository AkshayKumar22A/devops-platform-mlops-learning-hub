# Boston House Prices: MLflow Regression Pipeline

This project consolidates the Boston housing assignment's `main`, `dtree`, and `kernelridge` branch behavior into one runnable project on the learning hub's `main` branch. It downloads the historical Boston housing dataset, uses a fixed train/test split, trains Decision Tree and Kernel Ridge regressors, reports evaluation metrics, saves both models, and tracks each run in MLflow.

The two original Decision Tree branches (`main` and `dtree`) contain the same implementation. The `kernelridge` branch adds a second model. In this consolidated version, `python train.py` runs **both** variants by default; `--model` can select either one.

> **Dataset caveat:** Boston housing is a historical teaching dataset with known ethical and methodological problems, including the `B` feature. It was removed from scikit-learn's built-in datasets. Use it only to study ML workflows, not for real property or policy decisions.

## What happens when you run it

1. Download the data from [Carnegie Mellon University's dataset mirror](https://lib.stat.cmu.edu/datasets/boston) over HTTPS.
2. Reassemble the dataset's two-line records into 13 numeric features and the `MEDV` target.
3. Use a deterministic 80/20 train/test split with a configurable random seed.
4. Fit both branch variants:
   - `DecisionTreeRegressor(random_state=...)`
   - `KernelRidge(alpha=...)`
5. Calculate MAE, MSE, and R-squared on the held-out test data.
6. Save a `.joblib` artifact per model and log parameters, metrics, and artifacts as separate MLflow runs.

## Requirements

- Python 3.11 or newer.
- Internet access to download the dataset on the first run.

## Run locally

From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python train.py
```

By default, the script trains both models. Run one variant at a time with:

```bash
python train.py --model decision-tree
python train.py --model kernel-ridge --alpha 1.0
```

`train2.py` remains as a compatibility entry point for the original `kernelridge` branch and runs the Kernel Ridge variant only:

```bash
python train2.py
```

## Outputs and experiment tracking

- `models/decision_tree.joblib` - Decision Tree model.
- `models/kernel_ridge.joblib` - Kernel Ridge model.
- `mlflow.db` and `mlruns/` - local MLflow tracking metadata and run artifacts.

Generated files are ignored by Git. Inspect runs with:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Open the address printed by MLflow, usually `http://127.0.0.1:5000`. You can set `MLFLOW_TRACKING_URI` to use a different tracking store.

## How the original branches are consolidated

| Original branch | Contribution in this project |
| --- | --- |
| `main` | Decision Tree regression; available with `--model decision-tree`. |
| `dtree` | Same Decision Tree behavior; retained as part of the same model variant rather than a separate hub branch. |
| `kernelridge` | Kernel Ridge regression; available with `--model kernel-ridge` or `train2.py`. |

No source branch is checked out during CI. Both model implementations live in this project on the learning hub's `main` branch.

## Project files

- `train.py` - data parsing, model selection, training, evaluation, and MLflow logging.
- `train2.py` - compatibility entry point for Kernel Ridge.
- `requirements.txt` - runtime dependencies.

The GitHub Actions workflow runs both models, verifying that the remote dataset can be loaded and both model artifacts can be produced.
