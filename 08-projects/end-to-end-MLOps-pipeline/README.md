# End-to-End MLOps: Olivetti Face Classifier

This project combines the face-classification assignment's training, evaluation, Flask upload interface, Docker image, and Kubernetes deployment into one local workflow. It uses scikit-learn's Olivetti faces dataset and a Decision Tree classifier.

> **Educational use only:** The dataset contains face images and identity labels. This demo is not suitable for identifying people or making security or other consequential decisions.

## What the pipeline does

1. Downloads the Olivetti faces dataset (400 grayscale images across 40 classes).
2. Makes a deterministic, stratified 70/30 train/test split (seed `42` by default).
3. Trains a `DecisionTreeClassifier` and saves it to `models/savedmodel.joblib`.
4. Evaluates that saved model on the same held-out split.
5. Serves a browser upload form with Flask. PNG, JPEG, GIF, and BMP images up to 5 MB are converted to grayscale, resized to 64x64, and classified. The service renders a small preview in the response and does not persist uploaded images.
6. Packages the model and Flask app in a non-root Docker image. The Kubernetes manifest provides a Deployment, ClusterIP Service, health probes, and resource limits.

## Requirements

- Python 3.12 (the same version used by CI and the container).
- Internet access for the first Olivetti dataset download.
- Docker for the container steps.
- `kubectl` and a local Kubernetes cluster such as kind or minikube for the optional deployment.

## Train, test, and serve locally

From this directory:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python train.py
python test.py
python app.py
```

The app listens on `http://127.0.0.1:8000`.

- `GET /healthz` is the process liveness check.
- `GET /readyz` returns `503` until the model artifact can be loaded.
- `GET /` serves the upload form.
- `POST /` accepts a multipart form with an `image` field and renders the predicted class and confidence.

Generate a sample from the public dataset and submit it to the form:

```bash
python - <<'PY'
from PIL import Image
from sklearn.datasets import fetch_olivetti_faces

faces = fetch_olivetti_faces()
Image.fromarray((faces.images[0] * 255).astype("uint8")).save("/tmp/olivetti-sample.png")
PY
curl -F image=@/tmp/olivetti-sample.png http://127.0.0.1:8000/
```

## Build and smoke-test Docker

Train the model first so the Docker build has the artifact to copy:

```bash
docker build -t end-to-end-mlops-pipeline:local .
docker run --rm -p 8000:8000 end-to-end-mlops-pipeline:local
```

Check `http://127.0.0.1:8000/readyz` and upload the sample image using the command above. The Docker build excludes `static/uploads/` and local caches.

## Deploy to a local Kubernetes cluster

Build the image, then load it into the cluster. For kind:

```bash
kind load docker-image end-to-end-mlops-pipeline:local
```

For minikube:

```bash
minikube image load end-to-end-mlops-pipeline:local
```

Apply the Deployment and Service:

```bash
kubectl apply -f k8_deployment.yaml
kubectl rollout status deployment/image-classifier-deployment
kubectl port-forward service/image-classifier-service 8080:80
```

Open `http://127.0.0.1:8080/` and use the form. Remove the resources when finished:

```bash
kubectl delete -f k8_deployment.yaml
```

## Consolidated branch behavior

| Original assignment branch | Included behavior |
| --- | --- |
| `main` | Assignment overview and project description. |
| `dev` | Decision Tree training and held-out evaluation. |
| `docker_cicd` | Flask image upload, Docker packaging, and Kubernetes deployment. |

All three branches' behavior is represented locally in this project. The GitHub Actions workflow does not clone upstream branches: it installs the local dependencies, runs training and evaluation, builds the inference image, and smoke-tests readiness, health, and a real image upload. The Boston housing project is a separate regression pipeline.
