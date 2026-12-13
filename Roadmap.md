# DevOps, Platform Engineering & MLOps Roadmap

This is a hands-on curriculum, not a checklist of products to memorize. Learn the underlying concepts, build small systems, break them safely, observe what happened, and write down how to recover them. The destination is being able to build and operate a small, reproducible ML platform—not merely to run commands from a tutorial.

The path is deliberately layered. Linux, Git, networking, scripting, and programming are the foundation. Containers, Kubernetes, CI/CD, and configuration management build on it. Observability and platform engineering make those systems operable. MLOps then applies the same engineering discipline to data, models, training, deployment, and monitoring.

## How to use this roadmap

1. Follow the phases in sequence. It is fine to skim a topic you already know, but complete its exit gate before moving on.
2. For every topic, make a small lab repository or commit a working example here. Write down the goal, prerequisites, commands, expected result, failure modes, and cleanup.
3. Prefer a local VM, container, or local Kubernetes cluster. Do not use production credentials or deploy public endpoints for early exercises.
4. Read a concept, follow one guided exercise, then repeat it without the guide and change one requirement. That last step is where the learning becomes yours.
5. Keep a learning log in `docs/` or in your notes. Record what you expected, what happened, how you diagnosed it, and how you would make the system safer.
6. Use the "Done when" criteria as gates. Watching a course is preparation, not completion.

## Repository structure

```text
01-linux-scripting/
  bash/                       scripts, shellcheck, robust CLI utilities
  systemd/                    units, timers, logs, service lifecycle
  networking/                 DNS, IP, routing, ports, TLS, troubleshooting
02-programming/
  python/                     automation, tests, APIs, ML tooling
  go/                         small infrastructure and platform tools
  rust/                       optional systems-programming track
03-containers/
  docker/dockerfiles/         image builds, layers, security
  docker/compose/             local multi-service environments
  kubernetes/manifests/       workloads, configuration, networking
  kubernetes/helm/            reusable, configurable packages
  kubernetes/kustomize/       overlays and environment composition
04-cicd/
  github-actions/             repository automation and delivery
  jenkins/                    controller, agents, declarative pipelines
  pipelines/                  CI/CD design exercises and examples
05-config-mgmt/
  ansible/playbooks/          repeatable host configuration
  ansible/roles/              reusable configuration units
  terraform/modules/          reusable infrastructure modules
  terraform/environments/     isolated environment composition
06-platform-engineering/
  internal-developer-platform/ golden paths, templates, self-service
  service-mesh/               traffic, identity, policy, telemetry
  observability/              metrics, logs, traces, SLOs
07-mlops/
  ml-pipelines/               data and model workflows
  model-serving/              API and inference runtimes
  experiment-tracking/        parameters, metrics, artifacts, lineage
08-projects/
  01-cicd-pipeline-for-microservice/
  02-k8s-cluster-with-ansible/
  03-gitops-workflow/
  04-end-to-end-ml-platform/
  boston-house-prices-mlflow-pipeline/      Decision Tree + Kernel Ridge, MLflow
  end-to-end-MLOps-pipeline/                face classifier, Flask, Docker, Kubernetes
docs/
  cheatsheets/
  architecture-diagrams/
scripts/
  setup/
  cleanup/
```

## Prerequisites and lab workstation

### Skills to acquire early

- Use a terminal, navigate the filesystem, edit text, inspect processes, and read command help.
- Use Git branches, commits, diffs, and pull requests. Keep each experiment in a small, reviewable change.
- Understand basic IP addresses, DNS names, TCP/UDP ports, HTTP, SSH, and TLS certificates.
- Be comfortable reading YAML and JSON. YAML indentation and types matter.
- Know how to create a virtual environment, install dependencies, and run tests.

### Recommended local lab

- A Linux VM or Linux host for systemd and host-administration exercises. Keep snapshots so you can restore a broken lab.
- Docker Desktop or Docker Engine for container labs.
- kind (Kubernetes in Docker) or minikube for Kubernetes. Begin with one local cluster.
- Python 3.11+ for the included MLOps projects. Use their project-specific dependency instructions.
- `git`, `curl`, `jq`, `make`, `yamllint`, `shellcheck`, and `kubectl`; install tools only when a module needs them.
- An editor with YAML, Python, shell, Dockerfile, and Kubernetes support.

Avoid building a cloud environment before you understand networking, cost controls, IAM, and cleanup. If a cloud lab is later useful, use a dedicated account, least-privilege identity, budgets/alerts, short-lived credentials, and a teardown checklist.

## Learning phases

### Phase 0 - Git, command line, and reproducible work

**Goal:** Be able to make a small change, inspect it, and explain how another person can reproduce it.

**Learn**

- Filesystem paths, file permissions, environment variables, exit codes, pipes, redirection, and process signals.
- Git status/diff/log, branches, commits, ignore rules, and how to undo an uncommitted change safely.
- Markdown and YAML basics; distinguish configuration from executable code.

**Hands-on labs**

1. Create a branch, add a short note and a tiny script, inspect the diff, commit, and merge it.
2. Write a README for a lab with prerequisites, exact run commands, expected output, and cleanup.
3. Put a dummy secret in an ignored `.env` file and verify `git status` does not show it. Never use a real secret for this exercise.
4. Make a command fail intentionally; inspect its exit code and make a shell script stop on errors.

**Deliverable:** A clean repository change that a friend can follow from a fresh clone.

**Resources**

- Git book (free): [Pro Git](https://git-scm.com/book/en/v2)
- Git practice: [Learn Git Branching](https://learngitbranching.js.org/)
- GitHub learning: [GitHub Skills](https://skills.github.com/)
- Reference: [Git documentation](https://git-scm.com/docs)
- Video: [Git and GitHub beginner course search](https://www.youtube.com/results?search_query=freeCodeCamp+Git+and+GitHub+for+Beginners+full+course)

**Done when:** You can explain the difference between the working tree, index, and commit; review your own diff; and recover from a mistaken local edit without deleting unrelated work.

### Phase 1 - Linux operations and shell scripting

**Goal:** Operate a Linux machine confidently and automate safe, repeatable tasks.

#### Linux foundations

Learn processes, users/groups, permissions, packages, filesystems, mounts, logs, signals, memory, CPU, and basic troubleshooting. Practice `ps`, `top`, `free`, `df`, `du`, `find`, `grep`, `awk`, `sed`, `chmod`, `chown`, `journalctl`, and `systemctl` in a disposable VM.

**Labs**

1. Create a non-root user and a group; set least-privilege ownership on a test directory.
2. Find a large file and explain whether disk space is used by a file, an inode, or an open-but-deleted file.
3. Identify a process by PID, inspect its command and resources, and stop only the lab process.
4. Read a service's logs, identify a controlled failure, and restore the service.

#### Bash

Learn quoting, variables, arrays, functions, positional arguments, conditionals, loops, command substitution, exit codes, traps, and safe temporary files. Use `shellcheck` and a formatter. Prefer clear error messages over silent fallbacks.

**Labs**

1. Write a backup script that takes source and destination arguments, validates inputs, logs actions, and returns a non-zero status on failure.
2. Add `--help`, input validation, and a dry-run option.
3. Test missing paths, spaces in file names, unreadable files, and interrupted runs.
4. Add a cleanup trap for a temporary directory and prove that it runs after success and failure.

#### systemd

Understand units, dependencies, service types, restart behavior, environment files, timers, journald, and the difference between enabling and starting a service. Test only in a VM and do not replace system services.

**Labs**

1. Run a small local application as a dedicated user with a user-owned unit.
2. Add restart policy, environment configuration, and logs; deliberately introduce an invalid setting and diagnose it with `systemctl` and `journalctl`.
3. Replace a cron-style lab task with a systemd timer; inspect its last and next run.

**Resources**

- Interactive Linux lessons: [Linux Journey](https://linuxjourney.com/)
- Free book: [The Linux Command Line](https://linuxcommand.org/tlcl.php)
- Manual pages: [man7.org](https://man7.org/linux/man-pages/)
- Bash reference: [GNU Bash manual](https://www.gnu.org/software/bash/manual/)
- Shell lint: [ShellCheck](https://www.shellcheck.net/) and [ShellCheck wiki](https://github.com/koalaman/shellcheck/wiki)
- systemd reference: [systemd manual pages](https://www.freedesktop.org/software/systemd/man/latest/)
- Video: [Linux command line and administration course search](https://www.youtube.com/results?search_query=Learn+Linux+TV+Linux+command+line+system+administration+course)
- Video: [Bash scripting for beginners course search](https://www.youtube.com/results?search_query=freeCodeCamp+Bash+Scripting+Full+Course)

**Deliverable:** A tested Bash utility, a user-level service/timer, and a short incident note describing one failure and recovery.

**Done when:** You can inspect a machine without guessing, explain a service's current state and logs, and write a script that handles bad input without damaging unrelated files.

### Phase 2 - Networking fundamentals

**Goal:** Diagnose why one process cannot reach another, from name resolution through application protocol.

**Learn**

- IPv4/IPv6 addresses, CIDR/subnets, gateways, routes, ARP/neighbor discovery, DNS records and caching.
- TCP connection lifecycle, UDP, listening sockets, ports, firewalls, NAT, HTTP methods/status codes, TLS, certificates, proxies, and load balancing.
- Use `ip`, `ss`, `dig`, `getent`, `curl -v`, `openssl s_client`, and packet captures in a private lab.

**Hands-on labs**

1. Trace a DNS lookup and compare it with a direct IP request. Explain why the two results can differ.
2. Run a local HTTP server; use `ss` to identify its listening socket and `curl` to inspect its response.
3. Break a client/server lab by changing a port, DNS entry, route, or firewall rule; diagnose each layer before changing it back.
4. Generate a local development certificate and inspect its subject, issuer, expiration, and trust behavior. Do not disable TLS validation as a fix.
5. Draw a request path from a client through DNS, proxy/load balancer, service, and application.

**Resources**

- Practical networking reference: [Beej's Guide to Network Concepts](https://beej.us/guide/bgnet/)
- Cloudflare explainers: [Learning Center](https://www.cloudflare.com/learning/)
- DNS reference: [Cloudflare DNS learning center](https://www.cloudflare.com/learning/dns/what-is-dns/)
- HTTP reference: [MDN HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- TLS reference: [Let's Encrypt - How HTTPS works](https://letsencrypt.org/how-it-works/)
- Video: [Computer networking fundamentals course search](https://www.youtube.com/results?search_query=Practical+Networking+subnetting+DNS+TCP+explained)

**Deliverable:** A network troubleshooting runbook with a layered checklist and annotated request-flow diagram.

**Done when:** Given a failed local request, you can separately verify name resolution, route, socket, transport connection, TLS, and HTTP behavior.

### Phase 3 - Programming for automation and infrastructure

**Goal:** Write maintainable programs, not just scripts that work once.

#### Python - required foundation for this repository

Learn data types, functions, modules, exceptions, files, virtual environments, packaging basics, type hints, logging, `pytest`, HTTP clients, and JSON/YAML parsing. Learn to write small functions and test behavior without requiring a cloud account.

**Labs**

1. Turn the Phase 1 backup utility into a Python CLI with `argparse`, `pathlib`, logging, and unit tests.
2. Write a program that calls a public API, validates its response, handles timeout/HTTP errors, and emits structured JSON.
3. Read a YAML inventory and validate required fields; test malformed and missing values.
4. Build a minimal FastAPI health endpoint, a request-validation endpoint, and API tests.
5. Refactor one script into modules without changing its command-line behavior.

#### Go - recommended for cloud-native tooling

Learn packages, interfaces, error handling, modules, tests, contexts, HTTP servers/clients, concurrency basics, and build/release binaries. Prioritize readable error handling over clever concurrency.

**Labs**

1. Write a CLI that validates Kubernetes YAML files in a directory and reports all errors.
2. Write a small HTTP health service with graceful shutdown and tests.
3. Add timeouts and context cancellation to an API client.
4. Build a single static-ish binary for a target platform and document its build environment.

#### Rust - optional advanced track

Rust is useful for systems programming and learning ownership; it is not a prerequisite for the DevOps/MLOps projects. Learn ownership, borrowing, `Result`, enums, modules, tests, and basic async only after the core platform track is underway.

**Labs:** complete Rustlings, write a config parser with helpful errors, and build a small CLI that validates input without panicking on ordinary user mistakes.

**Resources**

- Python: [Official tutorial](https://docs.python.org/3/tutorial/), [Automate the Boring Stuff](https://automatetheboringstuff.com/), [pytest documentation](https://docs.pytest.org/), [Real Python](https://realpython.com/)
- Python books: *Effective Python* by Brett Slatkin; *Fluent Python* by Luciano Ramalho (advanced)
- Go: [A Tour of Go](https://go.dev/tour/), [Effective Go](https://go.dev/doc/effective_go), [Go by Example](https://gobyexample.com/), [Learn Go with Tests](https://quii.gitbook.io/learn-go-with-tests)
- Go books: *Learning Go* by Jon Bodner; *Cloud Native Go* by Matthew A. Titmus
- Rust: [The Rust Book](https://doc.rust-lang.org/book/), [Rustlings](https://rustlings.cool/), [Rust by Example](https://doc.rust-lang.org/rust-by-example/)
- Video: [Python beginner course search](https://www.youtube.com/results?search_query=freeCodeCamp+Python+for+Beginners+full+course)
- Video: [Go beginner course search](https://www.youtube.com/results?search_query=freeCodeCamp+Go+Golang+full+course)
- Video: [Rust beginner course search](https://www.youtube.com/results?search_query=freeCodeCamp+Rust+programming+course)

**Deliverables:** One Python CLI with tests and type hints, one Go service or CLI, and (optionally) a Rust CLI.

**Done when:** Your program has reproducible setup instructions, meaningful automated tests, clear errors, and no credentials hard-coded in source.

### Phase 4 - Containers and local development environments

**Goal:** Package an application and its runtime in a reproducible, inspectable image.

**Learn**

- Image versus container, layers, build context, registry, tags/digests, ports, volumes, environment, networking, health checks, and container lifecycle.
- Dockerfile instructions, multi-stage builds, caching, non-root users, minimal base images, secret handling, and image scanning.
- Docker Compose for a local multi-service application. Understand what Compose does and does not provide compared with Kubernetes.

**Hands-on labs**

1. Containerize the Phase 3 API; add a health check, non-root user, and `.dockerignore`.
2. Build the image twice and inspect cache behavior and image layers.
3. Run two services with Compose (API plus a dependency such as Redis or PostgreSQL); inspect DNS and service-to-service traffic.
4. Pass configuration through environment variables and a local ignored env file; verify no secret is baked into the image.
5. Run as a read-only filesystem where practical, drop unnecessary capabilities, and test that the app still works.
6. Tag an image with a version and digest; explain why `latest` is a poor deployment pin.

**Resources**

- Official: [Docker Get Started](https://docs.docker.com/get-started/), [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), [Compose quickstart](https://docs.docker.com/compose/gettingstarted/), [Build best practices](https://docs.docker.com/build/building/best-practices/)
- Security: [Docker security](https://docs.docker.com/engine/security/)
- Practice: [Play with Docker](https://labs.play-with-docker.com/)
- Book: *Docker Deep Dive* by Nigel Poulton
- Video: [Docker beginner course by TechWorld with Nana](https://www.youtube.com/watch?v=3c-iBn73dDE)
- Video: [Docker multi-stage builds and production images search](https://www.youtube.com/results?search_query=Docker+multi-stage+builds+non-root+images+best+practices)

**Deliverable:** A secure-ish, documented image and a Compose stack that can be started and torn down with one command.

**Done when:** Another learner can build and run the service without your local source tree mounted into the container, and you can explain what is included in the image.

### Phase 5 - Kubernetes foundations

**Goal:** Deploy, expose, configure, inspect, and safely remove a small application on a local cluster.

**Learn**

- Cluster, node, control plane, API server, scheduler, controller, Pod, Deployment, ReplicaSet, Service, Namespace.
- Labels/selectors, ConfigMaps, Secrets (including limitations), probes, resources, requests/limits, rollout, service discovery, storage, ingress/gateway concepts, RBAC, and network policy.
- Imperative commands for learning; declarative manifests and version control for repeatable operations.
- Helm for templated packages; Kustomize for overlays. Start with plain YAML first.

**Hands-on labs**

1. Create a kind or minikube cluster; inspect nodes, namespaces, and system components.
2. Deploy the container from Phase 4; expose it with a Service and use port-forwarding.
3. Break startup, readiness, and liveness separately. Observe events and explain restart/readiness behavior.
4. Add CPU/memory requests and limits. Use a deliberately small limit in a disposable namespace and inspect the outcome.
5. Configure a non-secret setting with ConfigMap and a secret-like dummy value with Secret; explain that base64 encoding is not encryption.
6. Add a second replica, delete a Pod, and observe self-healing.
7. Roll out a new image and roll it back. Record the exact commands and events.
8. Convert the plain manifests into a Kustomize base and dev overlay; only then package a second copy with Helm.
9. Practice RBAC with a service account that can read only one resource in one namespace.

**Resources**

- Official tutorial: [Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
- Concepts: [Kubernetes documentation](https://kubernetes.io/docs/concepts/), [kubectl cheat sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)
- Local cluster: [kind quick start](https://kind.sigs.k8s.io/docs/user/quick-start/) or [minikube start](https://minikube.sigs.k8s.io/docs/start/)
- Kustomize: [Kubectl Kustomize guide](https://kubectl.docs.kubernetes.io/guides/introduction/kustomize/)
- Helm: [Helm documentation](https://helm.sh/docs/)
- Practice: [Kubernetes by Example](https://kubernetesbyexample.com/) and [Killercoda Kubernetes scenarios](https://killercoda.com/kubernetes)
- Books: *Kubernetes Up & Running* by Kelsey Hightower, Brendan Burns, and Joe Beda; *Kubernetes Patterns* by Bilgin Ibryam and Roland Huß; *Kubernetes: The Definitive Guide* by Brendan Burns et al.
- Video: [Kubernetes course for beginners by TechWorld with Nana](https://www.youtube.com/watch?v=X48VuDVv0do)
- Video: [Kubernetes probes, Services, storage, and networking search](https://www.youtube.com/results?search_query=Kubernetes+readiness+liveness+probes+services+networking+hands+on)

**Deliverable:** A repository folder with plain manifests, Kustomize overlays, a Helm chart, and repeatable local-cluster instructions.

**Done when:** You can debug a failed Pod from `kubectl get/describe/logs/events`, explain why it is or is not ready, and clean up all lab resources.

### Phase 6 - CI/CD and software delivery

**Goal:** Make tests, builds, and releases repeatable and auditable.

**Learn**

- CI versus continuous delivery/deployment; immutable artifacts; build once/promote; versioning; approvals; rollback; pipeline permissions; secrets; caching; supply-chain provenance.
- GitHub Actions fundamentals: events, workflow/job/step, runners, artifacts, caches, environments, reusable workflows, permissions, and secrets.
- Jenkins fundamentals: controller/agent model, credentials, declarative pipeline, shared libraries, and maintenance responsibility.
- DORA metrics as system-level outcomes, not individual performance scores.

**Hands-on labs**

1. Add lint, tests, and build to a GitHub Actions workflow triggered by pull requests.
2. Cache dependencies with a key tied to lock/requirements files; verify that cache misses do not break correctness.
3. Upload test reports and build artifacts; download them in a later job.
4. Restrict token permissions and use environment protections. Do not print secret values in logs.
5. Build a container image; scan it and pin production actions by reviewed version or commit SHA.
6. Create a release workflow that tags an immutable image; deploy the same image to a test environment and require an approval before promotion.
7. Recreate one pipeline in Jenkins in a local lab or disposable VM, then document the operational cost of running a controller.
8. Practice rollback by deploying a known previous image digest, not by rebuilding old source ambiguously.

**Resources**

- GitHub Actions: [Official docs](https://docs.github.com/actions), [quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart), [security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- Jenkins: [Jenkins User Handbook](https://www.jenkins.io/doc/book/), [Pipeline syntax](https://www.jenkins.io/doc/book/pipeline/syntax/)
- CI workflow linter: [actionlint](https://github.com/rhysd/actionlint)
- Delivery research: [DORA resources](https://dora.dev/), [Accelerate book](https://itrevolution.com/product/accelerate/)
- Book: *Continuous Delivery* by Jez Humble and David Farley
- Video: [GitHub Actions beginner course search](https://www.youtube.com/results?search_query=GitHub+Actions+CI+CD+full+course+hands+on)
- Video: [Jenkins pipeline beginner course search](https://www.youtube.com/results?search_query=Jenkins+Declarative+Pipeline+beginner+hands+on)

**Deliverable:** A pull-request pipeline that tests and packages a service, plus a documented release/rollback path.

**Done when:** A failed test blocks a release; the pipeline never exposes secrets; and the deployed artifact is traceable to source and a commit.

### Phase 7 - Configuration management and infrastructure as code

**Goal:** Recreate host configuration and infrastructure from reviewed, repeatable definitions.

#### Ansible

Learn inventory, SSH, privilege escalation, modules, idempotence, variables, templates, handlers, roles, collections, vaults, and check mode. Start on local VMs or containers; do not target production.

**Labs**

1. Configure two disposable Linux VMs with the same baseline: user, packages, firewall rule, and a small service.
2. Run the playbook twice; prove the second run is idempotent.
3. Move common tasks into a role, add defaults and templates, and test on a fresh VM.
4. Use Ansible Vault for a dummy secret; never put the password or decrypted values in Git or logs.

#### Terraform - infrastructure as code extension

Learn providers, resources, variables, outputs, state, plans, modules, dependencies, and drift. Use a local provider or a tightly controlled cloud sandbox.

**Labs**

1. Create a local Terraform configuration and inspect `fmt`, `validate`, `plan`, `apply`, and `destroy`.
2. Change a resource and inspect the plan before applying.
3. Extract a reusable module and call it from an environment directory.
4. Explain what state contains, who can read it, how locking works, and why state files must not be committed if they contain sensitive values.
5. Add a cost and cleanup review step to every cloud lab. Destroy resources and verify the account has no remaining lab resources.

**Resources**

- Ansible: [Getting started](https://docs.ansible.com/ansible/latest/getting_started/index.html), [playbooks](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_intro.html), [roles](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_reuse_roles.html)
- Book: [Ansible for DevOps](https://www.ansiblefordevops.com/) by Jeff Geerling; video labs on [Jeff Geerling's channel](https://www.youtube.com/@JeffGeerling)
- Terraform: [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials), [language docs](https://developer.hashicorp.com/terraform/language), [style conventions](https://developer.hashicorp.com/terraform/language/style)
- Book: *Terraform: Up & Running* by Yevgeniy Brikman
- Video: [Ansible beginner course search](https://www.youtube.com/results?search_query=Ansible+for+beginners+hands+on+course)
- Video: [Terraform beginner course search](https://www.youtube.com/results?search_query=Terraform+beginner+full+course+hands+on)

**Deliverable:** An Ansible role and a Terraform module with a clean setup, plan, test, and teardown workflow.

**Done when:** You can start with a clean lab, apply the configuration twice without unwanted changes, explain state and secrets handling, and remove the lab safely.

### Phase 8 - Observability and SRE fundamentals

**Goal:** Know whether a service is healthy from user and system signals, and respond to failures using evidence.

**Learn**

- Metrics, logs, traces, context propagation, structured logging, cardinality, dashboards, alerts, and instrumentation.
- Golden signals (latency, traffic, errors, saturation), SLIs, SLOs, error budgets, alert quality, incident roles, and postmortems.
- OpenTelemetry as vendor-neutral instrumentation; Prometheus for metrics; Grafana for dashboards; logs/traces systems as optional local extensions.

**Hands-on labs**

1. Add request count, latency, error count, and structured logs to the API.
2. Run Prometheus and Grafana locally with Compose; scrape the API and make a dashboard with useful units and labels.
3. Create one actionable alert and simulate the condition. Tune it to avoid noisy per-instance symptoms.
4. Add OpenTelemetry spans to a request path and inspect a trace locally.
5. Introduce slow responses and errors; use a dashboard/logs/trace to identify the cause.
6. Write a one-page postmortem with impact, timeline, contributing factors, detection, recovery, and prevention actions.

**Resources**

- OpenTelemetry: [Documentation](https://opentelemetry.io/docs/) and [getting started](https://opentelemetry.io/docs/getting-started/)
- Prometheus: [Overview](https://prometheus.io/docs/introduction/overview/) and [first steps](https://prometheus.io/docs/introduction/first_steps/)
- Grafana: [Tutorials](https://grafana.com/tutorials/)
- SRE books, free online: [Google SRE books](https://sre.google/books/)
- SLO reference: [The Site Reliability Workbook](https://sre.google/workbook/)
- Book: *Observability Engineering* by Charity Majors, Liz Fong-Jones, and George Miranda
- Video: [Prometheus and Grafana monitoring course search](https://www.youtube.com/results?search_query=Prometheus+Grafana+monitoring+hands+on+full+course)
- Video: [OpenTelemetry traces and instrumentation search](https://www.youtube.com/results?search_query=OpenTelemetry+tracing+hands+on+Jaeger+course)

**Deliverable:** A locally observable service with a dashboard, SLO definition, actionable alert, and incident write-up.

**Done when:** You can answer "is the service healthy for users?" and diagnose a controlled failure using signals rather than guesswork.

### Phase 9 - Platform engineering and service mesh

**Goal:** Make the paved path for application teams safe, discoverable, and self-service.

**Learn**

- Internal developer platform (IDP), platform as a product, developer personas, golden paths, templates, service catalog, policy, and feedback loops.
- Distinguish a platform capability from a portal UI. A good platform reduces cognitive load while keeping ownership and operational responsibility clear.
- Service mesh concepts: sidecars or ambient data plane, control plane, mTLS, identity, traffic shifting, retries/timeouts, policy, telemetry, and failure modes.
- Start without a mesh. Add one only when a concrete requirement justifies its complexity.

**Hands-on labs**

1. Interview yourself as the application developer: list the steps needed to create, test, deploy, observe, and retire a service.
2. Create a small service template with repo layout, CI workflow, Dockerfile, Kubernetes manifests, ownership metadata, and runbook.
3. Add a basic service catalog entry and document service owner, dependencies, SLO, support contact, and lifecycle.
4. Add a policy check for required labels, resource requests, and probes.
5. On a local cluster, use a service mesh tutorial to enable mTLS and perform a canary traffic shift. Observe what the mesh adds and what can fail.
6. Compare the same service with and without the mesh. Record operational trade-offs and cleanup.

**Resources**

- Platform engineering: [CNCF Platform Engineering Maturity Model](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
- Community and patterns: [Platform Engineering](https://platformengineering.org/)
- Book: *Team Topologies* by Matthew Skelton and Manuel Pais; *Platform Engineering on Kubernetes* by Mauricio Salatino
- Backstage: [Getting started](https://backstage.io/docs/getting-started/)
- Istio: [Getting started](https://istio.io/latest/docs/setup/getting-started/) and [traffic management](https://istio.io/latest/docs/concepts/traffic-management/)
- Linkerd: [Getting started](https://linkerd.io/2/getting-started/)
- Video: [Internal developer platforms and golden paths search](https://www.youtube.com/results?search_query=platform+engineering+internal+developer+platform+golden+paths+talk)
- Video: [Service mesh concepts and Istio hands-on search](https://www.youtube.com/results?search_query=Istio+service+mesh+hands+on+mTLS+canary+course)

**Deliverable:** A small golden path that generates a deployable service and one decision record explaining when (or why not) to use a service mesh.

**Done when:** A new sample service can go from template to observable local deployment using documented steps, sensible defaults, and few hidden prerequisites.

### Phase 10 - MLOps foundations and model lifecycle

**Goal:** Understand the differences between ordinary application delivery and ML system delivery.

**Learn**

- ML problem framing, train/validation/test data, leakage, baseline models, metrics, reproducibility, feature preprocessing, and model serialization.
- The production system includes data, training code, model artifact, serving code, configuration, and monitoring—not just a serialized model.
- Data quality, dataset lineage, experiment tracking, model registry concepts, drift, model evaluation, and retraining triggers.
- Avoid claiming quality based on one metric or one split. Use a baseline and make evaluation methodology explicit.

**Hands-on labs**

1. Run the [Boston housing MLflow pipeline](08-projects/boston-house-prices-mlflow-pipeline/README.md); compare the Decision Tree and Kernel Ridge variants and inspect their parameters, metrics, and artifacts in MLflow.
2. Repeat a run with the same seed and verify reproducibility. Change a parameter and compare results.
3. Create a data validation check for schema, missing values, numeric range, and target distribution.
4. Document how the dataset is acquired, its license, provenance, and any privacy limitations.
5. Compare a baseline model to a more complex model using a held-out test set only once after model selection.
6. Track a run and model artifact; record code commit, dependency versions, data version, and evaluation results.

**Resources**

- Hands-on curriculum: [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- Full course materials: [Made With ML](https://madewithml.com/)
- Free course: [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- MLflow: [Documentation](https://mlflow.org/docs/latest/index.html) and [tracking quickstart](https://mlflow.org/docs/latest/ml/tracking/)
- Data versioning: [DVC documentation](https://dvc.org/doc) and [DVC get started](https://dvc.org/doc/start)
- Data validation: [Great Expectations documentation](https://docs.greatexpectations.io/)
- Books: *Designing Machine Learning Systems* by Chip Huyen; *Building Machine Learning Powered Applications* by Emmanuel Ameisen; *Machine Learning Engineering* by Andriy Burkov
- Video/course: [MLOps Zoomcamp video course search](https://www.youtube.com/results?search_query=DataTalksClub+MLOps+Zoomcamp+playlist)
- Video/course: [Full Stack Deep Learning lectures](https://www.youtube.com/results?search_query=Full+Stack+Deep+Learning+course+lectures)

**Deliverable:** A repeatable training run with versioned inputs, tracked metrics, tests, and an evaluation note.

**Done when:** Another person can identify exactly what was trained, on which data and code, with which parameters, and why the evaluation is credible.

### Phase 11 - ML pipelines, experiment tracking, and CI

**Goal:** Automate the model lifecycle while preserving meaningful quality gates.

**Learn**

- Pipeline stages, caching, artifact handoff, data/model versioning, experiment comparison, metadata, lineage, and failure recovery.
- Separate fast pull-request checks from expensive training. Do not run costly jobs for every small edit unless there is a reason.
- Define quality gates from a baseline and business constraints; do not hard-code a threshold without explaining its purpose.
- Model registry concepts: candidate, validation, approved, deployed, and retired.

**Hands-on labs**

1. Extend training with configuration and CLI parameters; save a report and model artifact.
2. Build tests for preprocessing, schema, deterministic split, metric calculation, and model load/predict.
3. Add a PR workflow that runs lint/tests; a separate workflow or manual dispatch for training.
4. Compare experiment runs and record the selected candidate, rejected alternatives, and reason.
5. Add a minimum model quality gate tied to a baseline. Test both pass and fail paths.
6. Practice a failed pipeline stage and resume from the last valid artifact.
7. Optionally add DVC or an orchestration tool after the simple workflow is clear; justify the added component.

**Tools to explore after basics**

- [MLflow](https://mlflow.org/docs/latest/index.html) for experiment tracking and model metadata.
- [DVC](https://dvc.org/doc) for data and pipeline versioning.
- [Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/) for Kubernetes-native ML workflows.
- [Metaflow](https://docs.metaflow.org/) for human-friendly workflow orchestration.
- [Prefect](https://docs.prefect.io/) or [Airflow](https://airflow.apache.org/docs/) for broader workflow orchestration.
- [ZenML](https://docs.zenml.io/) for an MLOps framework and stack abstractions.

**Books and videos**

- Book: *Practical MLOps* by Noah Gift and Alfredo Deza.
- Video: [MLflow experiment tracking hands-on search](https://www.youtube.com/results?search_query=MLflow+experiment+tracking+hands+on+tutorial)
- Video: [DVC data versioning and pipelines search](https://www.youtube.com/results?search_query=DVC+data+versioning+pipeline+hands+on+tutorial)

**Deliverable:** A tested training pipeline with an auditable artifact, experiment comparison, and CI quality gate.

**Done when:** A bad change fails early, a good run can be reproduced, and the chosen model has documented evidence rather than a guessed "best" score.

### Phase 12 - Model serving and production readiness

**Goal:** Serve predictions through a stable, validated API and operate it as a service.

**Learn**

- Request/response schema, input validation, feature order and preprocessing, batch versus online inference, latency, concurrency, model loading, startup/readiness, versioning, and failure behavior.
- Model artifact trust: pickle/joblib files can execute unsafe code when loaded. Load only artifacts from a trusted training pipeline and trusted storage.
- Resource sizing, autoscaling basics, model version rollout, canary/rollback, prediction logging, privacy, and monitoring.

**Hands-on labs**

1. Run the [end-to-end Olivetti face MLOps project](08-projects/end-to-end-MLOps-pipeline/README.md); train the classifier, evaluate its saved artifact, exercise the Flask upload/API, build its Docker image, and deploy it locally with Kubernetes.
2. Test correct features, wrong feature count, non-numeric values, missing model, and invalid model artifact.
3. Exercise `/health` and `/ready` separately. Demonstrate why process liveness does not prove model readiness.
4. Build and scan a non-root container; inspect layers and runtime dependencies.
5. Deploy two replicas to a local cluster, observe requests during a rollout, and roll back.
6. Add structured request IDs, latency metrics, model version, and safe error reporting. Do not log sensitive feature payloads by default.
7. Write a model-serving runbook covering startup, failure checks, artifact replacement, rollback, and cleanup.
8. Add load testing only after defining realistic traffic and resource limits.

**Resources**

- FastAPI: [Tutorial](https://fastapi.tiangolo.com/tutorial/)
- BentoML: [Documentation](https://docs.bentoml.com/)
- KServe: [Documentation](https://kserve.github.io/website/)
- MLflow deployment: [MLflow model deployment docs](https://mlflow.org/docs/latest/deployment/)
- Evidently: [Documentation](https://docs.evidentlyai.com/)
- Video: [FastAPI production API course search](https://www.youtube.com/results?search_query=FastAPI+model+serving+production+API+Docker+hands+on)
- Video: [KServe inference deployment course search](https://www.youtube.com/results?search_query=KServe+Kubernetes+model+serving+hands+on)

**Deliverable:** A model API with contract tests, Docker image, Kubernetes deployment, probes, resource requests, and rollback notes.

**Done when:** Invalid requests fail clearly, the model's feature contract is known, readiness reflects model availability, and deployment can be rolled back.

### Phase 13 - ML monitoring and responsible operations

**Goal:** Detect service and model problems without leaking data or creating misleading alerts.

**Learn**

- Service metrics versus model quality; data drift versus concept drift; delayed labels; fairness and subgroup checks; retraining decisions.
- Prediction and feature logging trade-offs, retention, privacy, PII minimization, access control, and auditability.
- Monitor the service with SLOs and the model with evaluation data. A drift score alone does not prove that model quality has fallen.

**Hands-on labs**

1. Generate synthetic feature traffic and compare its distribution with the training data.
2. Simulate a shift; measure it and document why a shift alert does not automatically trigger retraining.
3. If labels are available, calculate quality over time; if not, clearly identify the limitation.
4. Add metrics for request latency/errors, model version, and prediction counts without high-cardinality user identifiers.
5. Define an alert, owner, runbook, and action for each signal.
6. Review a sample request log for sensitive data and redact or remove fields that are not needed.

**Resources**

- [Evidently AI documentation](https://docs.evidentlyai.com/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Google ML Test Score paper](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)
- Book: *Reliable Machine Learning* by Cathy Chen et al. (free online edition and references are available through the publisher/site)
- Video: [ML model monitoring and drift detection search](https://www.youtube.com/results?search_query=machine+learning+model+monitoring+data+drift+hands+on)

**Deliverable:** A monitoring dashboard and a model/service response playbook with explicit thresholds, caveats, and owners.

**Done when:** The team can distinguish an API outage from a model-quality issue and explain what evidence is required before retraining or rollback.

## Capstone projects

Keep each capstone small enough to finish. A useful capstone includes architecture, tests, security notes, observability, a demo, and teardown instructions—not just a large pile of YAML.

### 01 - CI/CD pipeline for a microservice

**Build:** A small API, tests, linting, container build, image scan, immutable image tag, and a deployment to a local Kubernetes cluster.

**Acceptance criteria**

- A pull request runs tests and blocks on failure.
- The release image is traceable to a commit and not built from an unreviewed branch.
- The deployment uses probes, resources, and a rollback path.
- README includes architecture, local steps, expected output, and cleanup.

### 02 - Kubernetes cluster with Ansible

**Build:** Use disposable VMs and Ansible to configure a small lab. Prefer a supported cluster bootstrap method; treat this as a learning lab, not a production cluster.

**Acceptance criteria**

- Inventory and roles are clear and repeatable.
- Re-running configuration is idempotent.
- Lab credentials are not committed.
- Setup, validation, failure recovery, and full teardown are documented.

### 03 - GitOps workflow

**Build:** A local cluster reconciled from Git using Argo CD or Flux. Keep application source and environment configuration separate enough to understand promotion.

**Acceptance criteria**

- A reviewed Git change changes cluster state through reconciliation.
- Manual drift is visible and returns to declared state (or is deliberately adopted).
- Secrets are handled with a documented safe approach; plaintext credentials do not enter Git.
- Promotion and rollback are explained and demonstrated.

### 04 - End-to-end ML platform

**Build:** A reproducible training pipeline, tracked experiment, artifact, API, container, Kubernetes deployment, and operational monitoring.

**Acceptance criteria**

- Data provenance, model evaluation, and artifact lineage are recorded.
- CI validates code and contracts; expensive training is intentionally triggered.
- Serving supports readiness, resource limits, version identification, and rollback.
- The demo includes a successful prediction and at least one failure/recovery scenario.
- Monitoring covers service health and at least one model/data quality signal with limitations stated.

### Included MLOps projects

- [Boston house prices MLflow pipeline](08-projects/boston-house-prices-mlflow-pipeline/README.md) consolidates the Decision Tree and Kernel Ridge assignment variants in one local training workflow.
- [End-to-end Olivetti face MLOps pipeline](08-projects/end-to-end-MLOps-pipeline/README.md) consolidates model training/evaluation with Flask serving, Docker, and Kubernetes.
- The projects are independent examples, not a producer/consumer pair. Both implementations and their CI checks live in this repository; no external branch checkout is required.

## Safe and repeatable lab practices

- Use disposable VMs, local containers, and local Kubernetes clusters for destructive experiments.
- Never paste real credentials into source files, command history, screenshots, logs, notebooks, or chat.
- Keep `.env`, private keys, kubeconfigs, Terraform state, ML datasets, databases, and generated model files out of Git unless there is an explicit, reviewed reason.
- Use least privilege; prefer short-lived credentials; rotate any credential that is accidentally exposed.
- Before a cloud lab: estimate cost, set budget alerts, choose a cleanup owner/time, and verify deletion afterward.
- Pin dependencies and images for repeatability. Treat supply-chain scanning as a signal to investigate, not proof of safety.
- Treat externally sourced model artifacts and pickle/joblib files as untrusted. Do not load them in a privileged process.
- Use synthetic or public permitted datasets for practice; check licenses and privacy requirements before redistribution.
- Document expected failure cases and cleanup alongside setup instructions.

## Suggested study cadence

Use the cadence that fits your life; the weeks below are an example, not a deadline.

| Weeks | Focus | Minimum hands-on outcome |
| --- | --- | --- |
| 1-2 | Git, Linux CLI, Bash | A tested, safe utility and a troubleshooting note |
| 3 | Networking and systemd | A local service plus a layered troubleshooting runbook |
| 4-5 | Python, tests, API | A tested CLI and small HTTP service |
| 6 | Go (Rust optional) | A small infrastructure-oriented CLI or service |
| 7-8 | Docker and Compose | Reproducible non-root image and local multi-service stack |
| 9-11 | Kubernetes | Deployment, service, probes, config, resources, Kustomize |
| 12-13 | CI/CD | Pull-request checks, image build, release and rollback |
| 14-15 | Ansible and Terraform | Idempotent host config and a reviewed infrastructure plan |
| 16-17 | Observability and platform | SLO dashboard, runbook, and service template |
| 18+ | MLOps | Training, serving, monitoring, and an integrated capstone |

After each phase, spend at least as much time building and debugging as watching or reading. Revisit topics when a project exposes a real knowledge gap.

## Portfolio and progress checklist

- [ ] Git/Linux/Bash: tested utility, user-level service, and troubleshooting runbook.
- [ ] Networking: request-flow diagram and layered diagnostic steps.
- [ ] Programming: tested Python project and a Go tool/service.
- [ ] Containers: non-root image, Compose stack, and build notes.
- [ ] Kubernetes: plain manifests, Kustomize overlay, Helm chart, probes, resources, and rollback.
- [ ] CI/CD: PR checks, artifact/image build, permissions review, and release procedure.
- [ ] Ansible/Terraform: idempotence, module/role structure, state/secret handling, and teardown.
- [ ] Observability: dashboard, SLO, actionable alert, and incident report.
- [ ] Platform: golden path template and a short platform design decision record.
- [ ] MLOps: tracked, repeatable training; tested model API; deployed artifact; monitoring and rollback.
- [ ] Each project has a clear README, architecture diagram, setup, test, expected output, security notes, cleanup, and a short demo.

## Resource selection notes

- Start with official documentation for commands, APIs, and current behavior; use books and courses to build a mental model.
- Video links that use YouTube search are intentional: they lead to current results for the named topic rather than relying on a potentially removed individual upload.
- Free materials are identified where practical. Some books and training platforms are paid; check editions, access, and licensing before purchasing or redistributing.
- Tools evolve. Prefer the docs' current supported version and record the version used in each project.
