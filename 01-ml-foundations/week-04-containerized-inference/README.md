# Week 04 — Containerized Inference

## Overview
This week focuses on image layers, pinned dependencies, artifact packaging, health checks, non-root execution.. It matters in production ML infrastructure because model behavior and service behavior must remain understandable as data, traffic, and artifacts change. The goal is an engineering experiment with traceable evidence, not a pre-solved implementation.

## Learning Objectives
By the end of the week, you should be able to:

- Explain image layers, pinned dependencies, artifact packaging, health checks, non-root execution. and identify one operational consequence.
- Make and defend a design choice for the assignment using measured or testable evidence.
- Record enough context for another engineer to reproduce your result.

## Prerequisites
Week 03 establishes the artifact and workflow used here; revisit its notes before starting.

## Learning Resources
[Docker: build best practices](https://docs.docker.com/build/building/best-practices/), [Docker: multi-stage builds](https://docs.docker.com/build/building/multi-stage/), [FastAPI: Docker deployment](https://fastapi.tiangolo.com/deployment/docker/)

Read the relevant sections before coding. Use the official documentation as the authority for API behavior and note the version you used.

## Key Concepts
Image layers, pinned dependencies, artifact packaging, health checks, non-root execution..

Treat the assignment as a small production design problem: state assumptions, define input and output contracts, choose failure behavior, and consider how the choice affects correctness, latency, resource use, and operational support. Keep data and artifacts reproducible, and make hidden state visible in logs or metadata where appropriate.

## Hands-on Assignment
Containerize the inference service and define reproducible build and integration-test steps.

### Functional Requirements
- Define the input, output, and failure contracts before implementation.
- Include a small, deterministic local workload and a repeatable command or procedure.
- Preserve provenance: record configuration, software versions, and source revision where relevant.
- Produce an artifact that can be inspected by a reviewer (report, manifest, API contract, dashboard, or design record).
- Explain and handle at least one invalid-input or dependency-failure case.

### Technical Constraints
Use a small base image, pinned runtime dependencies, explicit artifact strategy, and no credentials in image layers.
- Use Python 3.11+ for Python work and keep dependencies scoped to this week.
- Keep cloud services optional and avoid committing secrets, private data, generated model binaries, or large datasets.
- The repository describes requirements only; implement the assignment yourself.

### Suggested Project Structure
Adapt this layout to the task. Add only directories you need.

```text
week-04-containerized-inference/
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
Build twice and compare inputs; start container, exercise health and prediction, inspect logs and termination behavior.

Record raw measurements with units, sample count, environment and workload. Keep interpretation separate from observation; do not invent results. If hardware or a service is unavailable, document the limitation and complete a design or CPU-compatible alternative.

### Definition of Done
- [ ] Assignment implementation and usage instructions are complete.
- [ ] Normal, boundary, and failure behavior have been verified.
- [ ] Evidence and assumptions are recorded; no results are fabricated.
- [ ] Trade-offs and at least one operational failure mode are explained.
- [ ] Notes below are filled in by the learner.

**Acceptance focus:** Image builds from a clean checkout; container serves one valid request; startup and artifact failures are diagnosable.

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
