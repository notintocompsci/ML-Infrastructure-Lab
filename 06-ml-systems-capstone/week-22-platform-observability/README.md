# Week 22 — ML Platform Observability

## Overview
This week focuses on golden signals, model quality, trace context, cardinality, dashboards and actionable alerting.. It matters in production ML infrastructure because model behavior and service behavior must remain understandable as data, traffic, and artifacts change. The goal is an engineering experiment with traceable evidence, not a pre-solved implementation.

## Learning Objectives
By the end of the week, you should be able to:

- Explain golden signals, model quality, trace context, cardinality, dashboards and actionable alerting. and identify one operational consequence.
- Make and defend a design choice for the assignment using measured or testable evidence.
- Record enough context for another engineer to reproduce your result.

## Prerequisites
Week 21 establishes the artifact and workflow used here; revisit its notes before starting.

## Learning Resources
[OpenTelemetry: Python](https://opentelemetry.io/docs/languages/python/), [Prometheus: instrumentation](https://prometheus.io/docs/practices/instrumentation/), [Grafana dashboards](https://grafana.com/docs/grafana/latest/dashboards/)

Read the relevant sections before coding. Use the official documentation as the authority for API behavior and note the version you used.

## Key Concepts
Golden signals, model quality, trace context, cardinality, dashboards and actionable alerting..

Treat the assignment as a small production design problem: state assumptions, define input and output contracts, choose failure behavior, and consider how the choice affects correctness, latency, resource use, and operational support. Keep data and artifacts reproducible, and make hidden state visible in logs or metadata where appropriate.

## Hands-on Assignment
Instrument a serving service and create dashboards for latency, throughput, errors and a model-quality proxy.

### Functional Requirements
- Define the input, output, and failure contracts before implementation.
- Include a small, deterministic local workload and a repeatable command or procedure.
- Preserve provenance: record configuration, software versions, and source revision where relevant.
- Produce an artifact that can be inspected by a reviewer (report, manifest, API contract, dashboard, or design record).
- Explain and handle at least one invalid-input or dependency-failure case.

### Technical Constraints
Avoid high-cardinality labels and sensitive feature values; distinguish service health from model quality and data quality.
- Use Python 3.11+ for Python work and keep dependencies scoped to this week.
- Keep cloud services optional and avoid committing secrets, private data, generated model binaries, or large datasets.
- The repository describes requirements only; implement the assignment yourself.

### Suggested Project Structure
Adapt this layout to the task. Add only directories you need.

```text
week-22-platform-observability/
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
Generate controlled success/error/slow traffic; verify metrics, trace correlation and dashboard interpretation.

Record raw measurements with units, sample count, environment and workload. Keep interpretation separate from observation; do not invent results. If hardware or a service is unavailable, document the limitation and complete a design or CPU-compatible alternative.

### Definition of Done
- [ ] Assignment implementation and usage instructions are complete.
- [ ] Normal, boundary, and failure behavior have been verified.
- [ ] Evidence and assumptions are recorded; no results are fabricated.
- [ ] Trade-offs and at least one operational failure mode are explained.
- [ ] Notes below are filled in by the learner.

**Acceptance focus:** Dashboard definitions or screenshots and metric semantics are documented; alerts have actionable thresholds and owners.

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
