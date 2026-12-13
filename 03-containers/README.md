# Containers

Build and inspect images locally before deploying them. Follow [Phase 4](../Roadmap.md#phase-4---containers-and-local-development-environments) and [Phase 5](../Roadmap.md#phase-5---kubernetes-foundations).

- `docker/dockerfiles/` - reproducible, non-root images and build practices.
- `docker/compose/` - local multi-service development stacks.
- `kubernetes/manifests/` - plain Kubernetes resources.
- `kubernetes/helm/` - parameterized packages.
- `kubernetes/kustomize/` - bases and environment overlays.

Keep manifests small, document cleanup, and do not include credentials or generated artifacts.
