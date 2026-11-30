# CodeAgent-FailureBench

A runnable educational benchmark containing 20 Python bug-fixing tasks. It supports an OpenAI-compatible chat-completions agent or a manual corrected-file submission, hidden pytest tests, optional Docker isolation, JSON reports and JSONL trajectory logs.

## Requirements
- Python 3.10+
- Docker (recommended for isolated test execution)
- API mode: an OpenAI-compatible API key and model

## Install
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -e .
docker build -t codeagent-failurebench:latest .
```

## List tasks
```bash
cab list
```

## Run with an OpenAI-compatible model
```bash
export OPENAI_API_KEY="your-key"
export OPENAI_MODEL="gpt-4o-mini"
cab run --task PY-001 --mode api
```
For a compatible provider:
```bash
export OPENAI_BASE_URL="https://your-provider.example/v1"
cab run --task PY-001 --mode api --model "your-model"
```

## Run with a manually corrected file
Create a corrected Python file, then:
```bash
export CAB_PATCH_FILE="/absolute/path/to/corrected_solution.py"
cab run --task PY-001 --mode manual
```

## Local development without Docker
```bash
cab run --task PY-001 --mode manual --no-docker
```
**Warning:** `--no-docker` executes candidate code on your host. Use only with trusted code. Docker is also not a complete security boundary; use a hardened isolated runner for untrusted agents.

## Outputs
- `reports/<run_id>_result.json`: task result and test output
- `reports/<run_id>_trajectory.jsonl`: event-by-event trace
- `workspaces/<run_id>/solution.py`: candidate's submitted solution

## Current design and limitations
- 20 deterministic function-level Python tasks.
- Hidden tests are kept outside the agent workspace and mounted read-only into the Docker grader.
- Agent interface currently asks for a complete replacement `solution.py` in one model call. It is not yet a fully interactive terminal agent with iterative tool calls.
- Score is binary per task (100 for all hidden tests passing, otherwise 0).
- Failure categories are heuristic labels based on test output, not definitive causal diagnoses.
- The current examples are original educational tasks, not official SWE-bench instances.
- For stronger benchmark validity, add multi-file repositories, independent regression tests, human-reviewed tasks, repeated runs, cost/token metrics, and adversarial test audits.

## Research integrity
Do not give candidate agents the `tests_hidden/` directory, expected solutions, or grader source. In a production setup, run the grader in a separate service/container and restrict filesystem/network access.
