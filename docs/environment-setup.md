# Local Environment Setup

Keep the base setup intentionally small. Use Python 3.11+ and create an isolated environment inside the week you are studying.

```bash
cd 01-ml-foundations/week-01-ml-lifecycle
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install only the dependencies specified by that week's assignment. Record exact versions in the week's dependency manifest. Do not install Kubernetes, GPU libraries, databases, or serving platforms before a week requires them. Keep credentials in environment variables or a local ignored `.env` file; never commit them. For container and cluster weeks, follow official Docker, kind, and Kubernetes installation docs for your operating system.
