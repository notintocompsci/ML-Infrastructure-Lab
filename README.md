# ML Infrastructure Lab

A practical, local-first 24-week engineering laboratory for building and operating machine-learning systems. It is designed for experienced backend engineers moving toward ML Infrastructure, ML Platform, and ML Systems roles.

## Why this lab

ML systems combine data contracts, statistical behavior, distributed services, deployment, and operational measurement. This repository provides a progressive set of assignments to learn how those pieces interact. It is a learning environment, not a course website or a collection of solved projects.

## Learning philosophy

Work through **Read → Understand → Implement → Test → Benchmark → Document**. Weekly pages provide concepts, official references, acceptance criteria, and reflection prompts. You implement the assignments yourself; no benchmark or completion status is pre-filled.

## Prerequisites

- Backend engineering fundamentals, Git, HTTP, testing, and basic shell use.
- Python 3.11+; basic data manipulation is helpful.
- Docker and Kubernetes are introduced only when needed. A GPU, cloud account, and paid API are not required.
- See [prerequisites](docs/prerequisites.md) and [local setup](docs/environment-setup.md).

## Core technologies

Python, scikit-learn, PyTorch, FastAPI, MLflow, Docker, Kubernetes, KServe, OpenTelemetry, Prometheus, and Grafana. PostgreSQL appears only where persistence is useful. Dependencies are introduced incrementally.

## 24-week curriculum

Status checkboxes are learner-maintained. All weeks begin incomplete.

| Week | Topic | Learning Objectives | Practical Assignment | Status |
|---:|---|---|---|:---:|
| 01 | [ML Lifecycle](01-ml-foundations/week-01-ml-lifecycle/) | ML Lifecycle engineering concepts, trade-offs, and verification | Train and evaluate a small scikit-learn classifier and persist a versioned artifact. | [ ] |
| 02 | [Model Evaluation](01-ml-foundations/week-02-model-evaluation/) | Model Evaluation engineering concepts, trade-offs, and verification | Build an evaluation pipeline that compares at least two baseline classifiers and emits a machine-readable and human-readable report. | [ ] |
| 03 | [Model Inference](01-ml-foundations/week-03-model-inference/) | Model Inference engineering concepts, trade-offs, and verification | Design a FastAPI prediction service around the Week 01 artifact, with validated input and documented prediction response. | [ ] |
| 04 | [Containerized Inference](01-ml-foundations/week-04-containerized-inference/) | Containerized Inference engineering concepts, trade-offs, and verification | Containerize the inference service and define reproducible build and integration-test steps. | [ ] |
| 05 | [Online vs Batch Inference](02-model-serving/week-05-online-batch-inference/) | Online vs Batch Inference engineering concepts, trade-offs, and verification | Implement and compare request/response inference with a batch workflow over a fixed dataset. | [ ] |
| 06 | [Inference Performance](02-model-serving/week-06-inference-performance/) | Inference Performance engineering concepts, trade-offs, and verification | Create repeatable load experiments against the service and report p50/p95/p99, request rate, errors, and resource use. | [ ] |
| 07 | [Inference Optimization](02-model-serving/week-07-inference-optimization/) | Inference Optimization engineering concepts, trade-offs, and verification | Compare baseline serving with one cache strategy and one micro-batching strategy using representative requests. | [ ] |
| 08 | [Experiment Tracking](02-model-serving/week-08-experiment-tracking/) | Experiment Tracking engineering concepts, trade-offs, and verification | Track several controlled experiments in MLflow and compare parameters, metrics, source revision and artifacts. | [ ] |
| 09 | [Data Pipelines](03-mlops-pipelines/week-09-data-pipelines/) | Data Pipelines engineering concepts, trade-offs, and verification | Build a modular local pipeline from raw input through validation, preprocessing, training and artifact output. | [ ] |
| 10 | [Data Validation](03-mlops-pipelines/week-10-data-validation/) | Data Validation engineering concepts, trade-offs, and verification | Implement automated data quality gates for schema, missingness, ranges, categorical values and label integrity. | [ ] |
| 11 | [Model Registry](03-mlops-pipelines/week-11-model-registry/) | Model Registry engineering concepts, trade-offs, and verification | Register at least two tracked model versions and practice selecting, promoting and reverting a version. | [ ] |
| 12 | [Training Pipeline Automation](03-mlops-pipelines/week-12-training-automation/) | Training Pipeline Automation engineering concepts, trade-offs, and verification | Design a pipeline that trains, evaluates against a baseline, and conditionally promotes a candidate. | [ ] |
| 13 | [Kubernetes for ML](04-production-infrastructure/week-13-kubernetes/) | Kubernetes for ML engineering concepts, trade-offs, and verification | Deploy the containerized inference API to kind and expose it through a Kubernetes Service. | [ ] |
| 14 | [Inference Autoscaling](04-production-infrastructure/week-14-autoscaling/) | Inference Autoscaling engineering concepts, trade-offs, and verification | Run multiple inference replicas and evaluate a HorizontalPodAutoscaler under repeatable load. | [ ] |
| 15 | [Model Deployment Strategies](04-production-infrastructure/week-15-deployment-strategies/) | Model Deployment Strategies engineering concepts, trade-offs, and verification | Design a two-version deployment experiment with a small canary or shadow route and an explicit rollback path. | [ ] |
| 16 | [ML Serving Platforms](04-production-infrastructure/week-16-serving-platforms/) | ML Serving Platforms engineering concepts, trade-offs, and verification | Explore KServe and design or implement a minimal serving workflow sized to available local resources. | [ ] |
| 17 | [Model Drift](05-advanced-ml-systems/week-17-model-drift/) | Model Drift engineering concepts, trade-offs, and verification | Generate a controlled shifted dataset and create a drift report with detector assumptions and next actions. | [ ] |
| 18 | [Continuous Training](05-advanced-ml-systems/week-18-continuous-training/) | Continuous Training engineering concepts, trade-offs, and verification | Extend the training workflow with a simulated trigger and a quality-based retraining decision. | [ ] |
| 19 | [GPU and Accelerator Fundamentals](05-advanced-ml-systems/week-19-gpu-fundamentals/) | GPU and Accelerator Fundamentals engineering concepts, trade-offs, and verification | Use PyTorch to compare CPU and optional accelerator execution on a fixed workload; profile runtime and memory. | [ ] |
| 20 | [LLM Inference Fundamentals](05-advanced-ml-systems/week-20-llm-inference/) | LLM Inference Fundamentals engineering concepts, trade-offs, and verification | Benchmark a small locally available model or an explicitly documented mock/CPU path when model hardware is limited. | [ ] |
| 21 | [ML Serving System Design](06-ml-systems-capstone/week-21-serving-system-design/) | ML Serving System Design engineering concepts, trade-offs, and verification | Design an inference architecture and prototype one small component such as admission control or version-aware cache. | [ ] |
| 22 | [ML Platform Observability](06-ml-systems-capstone/week-22-platform-observability/) | ML Platform Observability engineering concepts, trade-offs, and verification | Instrument a serving service and create dashboards for latency, throughput, errors and a model-quality proxy. | [ ] |
| 23 | [ML Benchmarking](06-ml-systems-capstone/week-23-benchmarking/) | ML Benchmarking engineering concepts, trade-offs, and verification | Compare two serving approaches with a reproducible harness and publish an evidence-based engineering report. | [ ] |
| 24 | [Capstone: Production-Oriented ML Serving Platform](06-ml-systems-capstone/week-24-capstone/) | Capstone: Production-Oriented ML Serving Platform engineering concepts, trade-offs, and verification | Design and document a local-first platform integrating selected prior work; implement only as you progress through the assignments. | [ ] |

## Progress by month

### Month 1 — Machine Learning Fundamentals

- [ ] Week 01 — [ML Lifecycle](01-ml-foundations/week-01-ml-lifecycle/README.md)
- [ ] Week 02 — [Model Evaluation](01-ml-foundations/week-02-model-evaluation/README.md)
- [ ] Week 03 — [Model Inference](01-ml-foundations/week-03-model-inference/README.md)
- [ ] Week 04 — [Containerized Inference](01-ml-foundations/week-04-containerized-inference/README.md)

### Month 2 — Model Serving and Observability

- [ ] Week 05 — [Online vs Batch Inference](02-model-serving/week-05-online-batch-inference/README.md)
- [ ] Week 06 — [Inference Performance](02-model-serving/week-06-inference-performance/README.md)
- [ ] Week 07 — [Inference Optimization](02-model-serving/week-07-inference-optimization/README.md)
- [ ] Week 08 — [Experiment Tracking](02-model-serving/week-08-experiment-tracking/README.md)

### Month 3 — ML Pipelines and MLOps

- [ ] Week 09 — [Data Pipelines](03-mlops-pipelines/week-09-data-pipelines/README.md)
- [ ] Week 10 — [Data Validation](03-mlops-pipelines/week-10-data-validation/README.md)
- [ ] Week 11 — [Model Registry](03-mlops-pipelines/week-11-model-registry/README.md)
- [ ] Week 12 — [Training Pipeline Automation](03-mlops-pipelines/week-12-training-automation/README.md)

### Month 4 — Production ML Infrastructure

- [ ] Week 13 — [Kubernetes for ML](04-production-infrastructure/week-13-kubernetes/README.md)
- [ ] Week 14 — [Inference Autoscaling](04-production-infrastructure/week-14-autoscaling/README.md)
- [ ] Week 15 — [Model Deployment Strategies](04-production-infrastructure/week-15-deployment-strategies/README.md)
- [ ] Week 16 — [ML Serving Platforms](04-production-infrastructure/week-16-serving-platforms/README.md)

### Month 5 — Advanced ML Systems

- [ ] Week 17 — [Model Drift](05-advanced-ml-systems/week-17-model-drift/README.md)
- [ ] Week 18 — [Continuous Training](05-advanced-ml-systems/week-18-continuous-training/README.md)
- [ ] Week 19 — [GPU and Accelerator Fundamentals](05-advanced-ml-systems/week-19-gpu-fundamentals/README.md)
- [ ] Week 20 — [LLM Inference Fundamentals](05-advanced-ml-systems/week-20-llm-inference/README.md)

### Month 6 — ML Systems Engineering

- [ ] Week 21 — [ML Serving System Design](06-ml-systems-capstone/week-21-serving-system-design/README.md)
- [ ] Week 22 — [ML Platform Observability](06-ml-systems-capstone/week-22-platform-observability/README.md)
- [ ] Week 23 — [ML Benchmarking](06-ml-systems-capstone/week-23-benchmarking/README.md)
- [ ] Week 24 — [Capstone: Production-Oriented ML Serving Platform](06-ml-systems-capstone/week-24-capstone/README.md)

## How to use this repository

1. Begin with [learning methodology](docs/learning-methodology.md), [prerequisites](docs/prerequisites.md), and [environment setup](docs/environment-setup.md).
2. Work one weekly assignment at a time. Read its linked authoritative references and write down assumptions before implementation.
3. Add only the code, tests, and tools needed for the current week. Keep raw/large/private data and model artifacts out of Git.
4. Run and document your own verification and measurements. Include workload, environment, versions, and limitations.
5. Check off a week only after you decide it is complete. Progress tracking is manual.

## Repository structure

```text
ML-Infrastructure/
├── AGENTS.md
├── docs/                         # methodology, setup, architecture, resources
├── 01-ml-foundations/            # Weeks 01–04
├── 02-model-serving/             # Weeks 05–08
├── 03-mlops-pipelines/           # Weeks 09–12
├── 04-production-infrastructure/ # Weeks 13–16
├── 05-advanced-ml-systems/       # Weeks 17–20
├── 06-ml-systems-capstone/       # Weeks 21–24
└── shared/                       # intentionally empty reusable areas
```

See [architecture](docs/architecture.md) for boundaries and reuse guidance.

## Main learning resources

- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Google Cloud MLOps architecture](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) · [PyTorch](https://docs.pytorch.org/docs/stable/) · [MLflow](https://mlflow.org/docs/latest/)
- [FastAPI](https://fastapi.tiangolo.com/) · [Docker](https://docs.docker.com/) · [Kubernetes](https://kubernetes.io/docs/) · [KServe](https://kserve.github.io/website/docs/)
- [OpenTelemetry](https://opentelemetry.io/docs/) · [Prometheus](https://prometheus.io/docs/) · [Grafana](https://grafana.com/docs/)

The [curated resource index](docs/resources.md) and weekly pages connect references to assignments.

## Expected engineering outcomes

By the end, you should have practiced reproducible model evaluation, API and batch serving, load measurement, experiment and model lineage, data and training gates, Kubernetes deployment, drift reasoning, accelerator/LLM profiling, telemetry, and production system design. Outcomes depend on your own implementation and evidence; this repository does not claim completed work.

## License

Documentation and scaffold are provided under the [MIT License](LICENSE).

## Start here

Open [Week 01 — ML Lifecycle](01-ml-foundations/week-01-ml-lifecycle/README.md).
