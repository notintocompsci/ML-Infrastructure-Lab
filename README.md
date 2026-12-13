# ML Infrastructure Lab

A practical, local-first 24-week engineering laboratory for building and operating machine-learning systems. It is designed for experienced backend engineers moving toward ML Infrastructure, ML Platform, and ML Systems roles.

## Technologies

Python, scikit-learn, PyTorch, FastAPI, MLflow, Docker, Kubernetes, KServe, OpenTelemetry, Prometheus, and Grafana. PostgreSQL is introduced where persistence is useful. Dependencies are added only when a week needs them.

## 24-week curriculum

| Week | Topic | Practical Assignment | Status |
|---:|---|---|:---:|
| 01 | [ML Lifecycle](01-ml-foundations/week-01-ml-lifecycle/) | Train and evaluate a small scikit-learn classifier and persist a versioned artifact. | [ ] |
| 02 | [Model Evaluation](01-ml-foundations/week-02-model-evaluation/) | Build an evaluation pipeline that compares at least two baseline classifiers and emits a machine-readable and human-readable report. | [ ] |
| 03 | [Model Inference](01-ml-foundations/week-03-model-inference/) | Design a FastAPI prediction service around the Week 01 artifact, with validated input and documented prediction response. | [ ] |
| 04 | [Containerized Inference](01-ml-foundations/week-04-containerized-inference/) | Containerize the inference service and define reproducible build and integration-test steps. | [ ] |
| 05 | [Online vs Batch Inference](02-model-serving/week-05-online-batch-inference/) | Implement and compare request/response inference with a batch workflow over a fixed dataset. | [ ] |
| 06 | [Inference Performance](02-model-serving/week-06-inference-performance/) | Create repeatable load experiments against the service and report p50/p95/p99, request rate, errors, and resource use. | [ ] |
| 07 | [Inference Optimization](02-model-serving/week-07-inference-optimization/) | Compare baseline serving with one cache strategy and one micro-batching strategy using representative requests. | [ ] |
| 08 | [Experiment Tracking](02-model-serving/week-08-experiment-tracking/) | Track several controlled experiments in MLflow and compare parameters, metrics, source revision and artifacts. | [ ] |
| 09 | [Data Pipelines](03-mlops-pipelines/week-09-data-pipelines/) | Build a modular local pipeline from raw input through validation, preprocessing, training and artifact output. | [ ] |
| 10 | [Data Validation](03-mlops-pipelines/week-10-data-validation/) | Implement automated data quality gates for schema, missingness, ranges, categorical values and label integrity. | [ ] |
| 11 | [Model Registry](03-mlops-pipelines/week-11-model-registry/) | Register at least two tracked model versions and practice selecting, promoting and reverting a version. | [ ] |
| 12 | [Training Pipeline Automation](03-mlops-pipelines/week-12-training-automation/) | Design a pipeline that trains, evaluates against a baseline, and conditionally promotes a candidate. | [ ] |
| 13 | [Kubernetes for ML](04-production-infrastructure/week-13-kubernetes/) | Deploy the containerized inference API to kind and expose it through a Kubernetes Service. | [ ] |
| 14 | [Inference Autoscaling](04-production-infrastructure/week-14-autoscaling/) | Run multiple inference replicas and evaluate a HorizontalPodAutoscaler under repeatable load. | [ ] |
| 15 | [Model Deployment Strategies](04-production-infrastructure/week-15-deployment-strategies/) | Design a two-version deployment experiment with a small canary or shadow route and an explicit rollback path. | [ ] |
| 16 | [ML Serving Platforms](04-production-infrastructure/week-16-serving-platforms/) | Explore KServe and design or implement a minimal serving workflow sized to available local resources. | [ ] |
| 17 | [Model Drift](05-advanced-ml-systems/week-17-model-drift/) | Generate a controlled shifted dataset and create a drift report with detector assumptions and next actions. | [ ] |
| 18 | [Continuous Training](05-advanced-ml-systems/week-18-continuous-training/) | Extend the training workflow with a simulated trigger and a quality-based retraining decision. | [ ] |
| 19 | [GPU and Accelerator Fundamentals](05-advanced-ml-systems/week-19-gpu-fundamentals/) | Use PyTorch to compare CPU and optional accelerator execution on a fixed workload; profile runtime and memory. | [ ] |
| 20 | [LLM Inference Fundamentals](05-advanced-ml-systems/week-20-llm-inference/) | Benchmark a small locally available model or an explicitly documented mock/CPU path when model hardware is limited. | [ ] |
| 21 | [ML Serving System Design](06-ml-systems-capstone/week-21-serving-system-design/) | Design an inference architecture and prototype one small component such as admission control or version-aware cache. | [ ] |
| 22 | [ML Platform Observability](06-ml-systems-capstone/week-22-platform-observability/) | Instrument a serving service and create dashboards for latency, throughput, errors and a model-quality proxy. | [ ] |
| 23 | [ML Benchmarking](06-ml-systems-capstone/week-23-benchmarking/) | Compare two serving approaches with a reproducible harness and publish an evidence-based engineering report. | [ ] |
| 24 | [Capstone: Production-Oriented ML Serving Platform](06-ml-systems-capstone/week-24-capstone/) | Design and document a local-first platform integrating selected prior work; implement only as you progress through the assignments. | [ ] |

## Main learning resources

- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Google Cloud MLOps architecture](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) · [PyTorch](https://docs.pytorch.org/docs/stable/) · [MLflow](https://mlflow.org/docs/latest/)
- [FastAPI](https://fastapi.tiangolo.com/) · [Docker](https://docs.docker.com/) · [Kubernetes](https://kubernetes.io/docs/) · [KServe](https://kserve.github.io/website/docs/)
- [OpenTelemetry](https://opentelemetry.io/docs/) · [Prometheus](https://prometheus.io/docs/) · [Grafana](https://grafana.com/docs/)

## Engineering outcomes

Practice reproducible model evaluation, online and batch serving, load measurement, experiment and model lineage, data validation, gated training, Kubernetes deployment, drift analysis, accelerator and LLM profiling, observability, and production-oriented system design. The work and evidence come from your implementations; no assignment is marked complete in advance.
