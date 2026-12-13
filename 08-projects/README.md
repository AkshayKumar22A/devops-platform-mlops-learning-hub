# Hands-on Projects

These projects turn the topics in the [learning roadmap](../Roadmap.md) into runnable exercises and portfolio work. The two MLOps projects below contain the relevant implementations from the original assignment branches directly in this repository; they do not depend on checking out other repositories or branches.

## Consolidated MLOps projects

| Project | What it demonstrates | Start here |
| --- | --- | --- |
| Boston house prices MLflow pipeline | Historical Boston housing data, preprocessing, Decision Tree and Kernel Ridge regression, evaluation, model artifacts, and MLflow tracking. | [Project README](boston-house-prices-mlflow-pipeline/README.md) |
| End-to-end Olivetti face MLOps pipeline | Face-classifier training/evaluation, Flask upload UI, Docker, and Kubernetes. | [Project README](end-to-end-MLOps-pipeline/README.md) |

These are **independent projects** with different datasets and task types. The Boston project merges the original `main`/`dtree` Decision Tree behavior with the `kernelridge` model variant. The face project combines the original documentation scaffold, `dev` training/evaluation behavior, and `docker_cicd` Flask/container/Kubernetes behavior. Their code, tests, and deployment files are consolidated in this repository's `main` branch.

Run each project's tests and commands from the instructions in its README. The [MLOps Projects GitHub Actions workflow](../.github/workflows/mlops-projects.yml) tests both projects locally in this repository, runs their training/evaluation flows, and builds and smoke-tests the face-serving container. It does not check out upstream assignment branches, publish images, or deploy cloud resources.

## Capstone scaffolds

These folders contain starter briefs, not completed implementations. Use the linked roadmap acceptance criteria to scope each project and add your own code, tests, diagrams, and runbooks.

1. [CI/CD pipeline for a microservice](01-cicd-pipeline-for-microservice/README.md)
2. [Kubernetes cluster with Ansible](02-k8s-cluster-with-ansible/README.md)
3. [GitOps workflow](03-gitops-workflow/README.md)
4. [End-to-end ML platform](04-end-to-end-ml-platform/README.md)

For each project, document prerequisites, setup, exact test/run commands, expected behavior, failure recovery, security assumptions, and cleanup.
