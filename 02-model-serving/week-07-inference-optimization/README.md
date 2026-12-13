# Week 07 — Inference Optimization

## Overview
This week focuses on cache key correctness, ttl/invalidation, micro-batch wait trade-off, backpressure and limits.. It matters in production ML infrastructure because model behavior and service behavior must remain understandable as data, traffic, and artifacts change. The goal is an engineering experiment with traceable evidence, not a pre-solved implementation.

## Learning Objectives
By the end of the week, you should be able to:

- Explain cache key correctness, ttl/invalidation, micro-batch wait trade-off, backpressure and limits. and identify one operational consequence.
- Make and defend a design choice for the assignment using measured or testable evidence.
- Record enough context for another engineer to reproduce your result.

## Prerequisites
Week 06 establishes the artifact and workflow used here; revisit its notes before starting.

## Learning Resources
[FastAPI: concurrency and async](https://fastapi.tiangolo.com/async/), [Redis: client-side caching concepts](https://redis.io/docs/latest/develop/clients/client-side-caching/), [Ray Serve: batching](https://docs.ray.io/en/latest/serve/advanced-guides/dyn-req-batch.html)

Read the relevant sections before coding. Use the official documentation as the authority for API behavior and note the version you used.

## Key Concepts
Cache key correctness, TTL/invalidation, micro-batch wait trade-off, backpressure and limits..

Treat the assignment as a small production design problem: state assumptions, define input and output contracts, choose failure behavior, and consider how the choice affects correctness, latency, resource use, and operational support. Keep data and artifacts reproducible, and make hidden state visible in logs or metadata where appropriate.

## Hands-on Assignment
Compare baseline serving with one cache strategy and one micro-batching strategy using representative requests.

### Functional Requirements
- Define the input, output, and failure contracts before implementation.
- Include a small, deterministic local workload and a repeatable command or procedure.
- Preserve provenance: record configuration, software versions, and source revision where relevant.
- Produce an artifact that can be inspected by a reviewer (report, manifest, API contract, dashboard, or design record).
- Explain and handle at least one invalid-input or dependency-failure case.

### Technical Constraints
Cache only deterministic outputs with complete feature/version keys; bound cache and batch queues; provide overload behavior.
- Use Python 3.11+ for Python work and keep dependencies scoped to this week.
- Keep cloud services optional and avoid committing secrets, private data, generated model binaries, or large datasets.
- The repository describes requirements only; implement the assignment yourself.

### Suggested Project Structure
Adapt this layout to the task. Add only directories you need.

```text
week-07-inference-optimization/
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
Measure hit rate, p95, throughput, memory and output equivalence under repeated and unique inputs.

Record raw measurements with units, sample count, environment and workload. Keep interpretation separate from observation; do not invent results. If hardware or a service is unavailable, document the limitation and complete a design or CPU-compatible alternative.

### Definition of Done
- [ ] Assignment implementation and usage instructions are complete.
- [ ] Normal, boundary, and failure behavior have been verified.
- [ ] Evidence and assumptions are recorded; no results are fabricated.
- [ ] Trade-offs and at least one operational failure mode are explained.
- [ ] Notes below are filled in by the learner.

**Acceptance focus:** Trade-offs are supported by measured runs; stale-version and burst behavior are tested.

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
