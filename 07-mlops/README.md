# MLOps

Treat data, training code, model artifacts, serving, and monitoring as one lifecycle. Follow [Phases 10-13](../Roadmap.md#phase-10---mlops-foundations-and-model-lifecycle).

- `ml-pipelines/` - repeatable data and training workflows.
- `experiment-tracking/` - parameters, metrics, artifacts, and lineage.
- `model-serving/` - inference APIs and operational behavior.

Practice the full lifecycle with the independent [Boston housing MLflow regression pipeline](../08-projects/boston-house-prices-mlflow-pipeline/README.md) and [Olivetti face end-to-end MLOps project](../08-projects/end-to-end-MLOps-pipeline/README.md). The latter includes local training and evaluation, Flask serving, Docker, and Kubernetes.
