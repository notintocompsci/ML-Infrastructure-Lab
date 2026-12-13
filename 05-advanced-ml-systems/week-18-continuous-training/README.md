# Week 18 — Continuous Training

## Overview
This week focuses on trigger policies, data freshness, evaluation gates, rollback, lineage and safe retraining.. It matters in production ML infrastructure because model behavior and service behavior must remain understandable as data, traffic, and artifacts change. The goal is an engineering experiment with traceable evidence, not a pre-solved implementation.

## Learning Objectives
By the end of the week, you should be able to:

- Explain trigger policies, data freshness, evaluation gates, rollback, lineage and safe retraining. and identify one operational consequence.
- Make and defend a design choice for the assignment using measured or testable evidence.
- Record enough context for another engineer to reproduce your result.

## Prerequisites
Week 17 establishes the artifact and workflow used here; revisit its notes before starting.

## Learning Resources
[Google Cloud: MLOps architecture](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning), [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/)

Read the relevant sections before coding. Use the official documentation as the authority for API behavior and note the version you used.

## Key Concepts
Trigger policies, data freshness, evaluation gates, rollback, lineage and safe retraining..

Treat the assignment as a small production design problem: state assumptions, define input and output contracts, choose failure behavior, and consider how the choice affects correctness, latency, resource use, and operational support. Keep data and artifacts reproducible, and make hidden state visible in logs or metadata where appropriate.

## Hands-on Assignment
Extend the training workflow with a simulated trigger and a quality-based retraining decision.

### Functional Requirements
- Define the input, output, and failure contracts before implementation.
- Include a small, deterministic local workload and a repeatable command or procedure.
- Preserve provenance: record configuration, software versions, and source revision where relevant.
- Produce an artifact that can be inspected by a reviewer (report, manifest, API contract, dashboard, or design record).
- Explain and handle at least one invalid-input or dependency-failure case.

### Technical Constraints
Avoid retraining on every noisy alert; preserve current model when candidate fails; make trigger and decision auditable.
- Use Python 3.11+ for Python work and keep dependencies scoped to this week.
- Keep cloud services optional and avoid committing secrets, private data, generated model binaries, or large datasets.
- The repository describes requirements only; implement the assignment yourself.

### Suggested Project Structure
Adapt this layout to the task. Add only directories you need.

```text
week-18-continuous-training/
├── README.md
├── pyproject.toml                 # only if this week needs Python dependencies
├── src/                           # add when implementation begins
├── tests/                         # add when tests are written
└── results/                       # small, safe, reproducible reports only
```

### Testing and Verification
- Follow the completion statement below and test both the normal path and a failure or boundary case.
- Start from a clean checkout or documented environment; verify the output is readable and the command exits with the expected status.
- Check deterministic behavior where appropriate and compare online/offline or before/after results where the assignment calls for it.
- Document commands actually run; do not report checks that were not performed.

### Benchmarking or Experimentation
Exercise no-trigger, trigger with passing candidate, failing candidate and repeat trigger; inspect idempotency.

Record raw measurements with units, sample count, environment and workload. Keep interpretation separate from observation; do not invent results. If hardware or a service is unavailable, document the limitation and complete a design or CPU-compatible alternative.

### Definition of Done
- [ ] Assignment implementation and usage instructions are complete.
- [ ] Normal, boundary, and failure behavior have been verified.
- [ ] Evidence and assumptions are recorded; no results are fabricated.
- [ ] Trade-offs and at least one operational failure mode are explained.
- [ ] Notes below are filled in by the learner.

**Acceptance focus:** Decision table, lineage, gate thresholds and rollback behavior are documented; trigger can be simulated locally.

## Stretch Challenges
- Add a failure-injection scenario and document detection and recovery.
- Compare a second design choice under the same workload and explain the trade-off.
- Add a security, resource-bound, or reproducibility safeguard appropriate to this topic.

## Reflection Questions
1. Which assumption most affects correctness or capacity, and how would you validate it?
2. What failure would be hardest to detect from the evidence you collect?
3. What trade-off would change at ten times the data or request volume?
4. What would you ask in a design review before shipping this approach?

## Notes and Results

### Observations
<!-- Add your own notes. -->

### Measurements
<!-- Add actual measurements, including environment and workload. -->

### Decisions and Lessons
<!-- Record decisions, surprises, and follow-up questions. -->
