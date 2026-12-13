# DevOps, Platform Engineering & MLOps Learning Hub

A practical, build-as-you-learn repository for Linux, automation, containers, CI/CD, infrastructure, platform engineering, and MLOps.

## Repository map

```text
01-linux-scripting/       Linux, Bash, systemd, networking
02-programming/           Python, Go, and optional Rust
03-containers/            Docker, Compose, Kubernetes, Helm, Kustomize
04-cicd/                  GitHub Actions, Jenkins, pipeline practice
05-config-mgmt/           Ansible and Terraform infrastructure as code
06-platform-engineering/  IDPs, service mesh, observability
07-mlops/                 ML pipelines, serving, experiment tracking
08-projects/              End-to-end portfolio projects
docs/                     Cheatsheets and architecture diagrams
scripts/                  Safe setup and cleanup helpers
Roadmap.md                Full learning path and resource guide
```

## Hands-on projects

The two ready-to-run MLOps projects are independent examples with different datasets and goals:

1. [Boston house prices MLflow pipeline](08-projects/boston-house-prices-mlflow-pipeline/README.md) - consolidate Decision Tree and Kernel Ridge regression, compare held-out metrics, and track artifacts with MLflow.
2. [End-to-end Olivetti face MLOps pipeline](08-projects/end-to-end-MLOps-pipeline/README.md) - train and evaluate a classifier, then serve it through Flask, Docker, and Kubernetes.

The [project overview](08-projects/README.md) explains how the original assignment branch behavior is integrated into this repository's `main` branch. CI runs the local code and does not check out upstream branches.

Suggested local setup

- Linux: a Linux host or VM is recommended; macOS users can use a Linux VM for systemd-specific exercises.
- Containers: Docker Desktop, Docker Engine, or another OCI-compatible runtime.
- Kubernetes: kind or minikube for local clusters; do not start with a paid cloud cluster.
- Python: use a project-specific virtual environment and the project's dependency file.
