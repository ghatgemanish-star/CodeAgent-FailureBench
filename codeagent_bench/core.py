import json, os, re, shutil, subprocess, time, uuid
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
TASKS = json.loads((Path(__file__).parent / "tasks.json").read_text())

def get_task(task_id):
    for task in TASKS:
        if task["task_id"].lower() == task_id.lower():
            return task
    raise ValueError(f"Unknown task_id: {task_id}")

def create_workspace(task_id):
    task = get_task(task_id)
    run_id = f"{task_id.lower()}-{uuid.uuid4().hex[:8]}"
    work = ROOT / "workspaces" / run_id
    work.mkdir(parents=True)
    (work / "solution.py").write_text(task["buggy_code"])
    (work / "ISSUE.md").write_text(f"# {task_id}\n\n{task['issue']}\n")
    return work, run_id

class Trajectory:
    def __init__(self, run_id):
        self.path = ROOT / "reports" / f"{run_id}_trajectory.jsonl"
        self.path.parent.mkdir(exist_ok=True)
    def log(self, event, **kwargs):
        row = {"timestamp": datetime.now(timezone.utc).isoformat(),
               "event": event, **kwargs}
        with self.path.open("a") as f:
            f.write(json.dumps(row, default=str) + "\n")

def get_agent_patch(task, workspace, mode="api", model=None, base_url=None):
    source = (workspace / "solution.py").read_text()
    prompt = f"""You are a Python bug-fixing agent. Fix the issue in the supplied file.
Return ONLY the complete corrected Python file, without markdown fences.
Do not reveal or request hidden tests. Preserve the public function name.
ISSUE: {task['issue']}
CURRENT FILE:
{source}
"""
    if mode == "manual":
        patch_file = os.environ.get("CAB_PATCH_FILE")
        if not patch_file:
            raise ValueError("Manual mode requires CAB_PATCH_FILE=/path/to/corrected_solution.py")
        return Path(patch_file).read_text(), {"mode":"manual"}
    if mode != "api":
        raise ValueError("mode must be 'api' or 'manual'")
    try:
        from openai import OpenAI
    except ImportError:
        raise RuntimeError("Install API dependency: pip install openai")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Set OPENAI_API_KEY environment variable.")
    client = OpenAI(api_key=api_key, base_url=base_url or os.environ.get("OPENAI_BASE_URL"))
    model = model or os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    response = client.chat.completions.create(
        model=model,
        messages=[{"role":"system","content":"You are an expert Python debugging agent."},
                  {"role":"user","content":prompt}],
        temperature=0
    )
    content = response.choices[0].message.content or ""
    content = re.sub(r"^\s*```(?:python)?\s*|\s*```\s*$", "", content, flags=re.I)
    return content, {"mode":"api","model":model,
                      "usage":getattr(response,"usage",None).model_dump() if getattr(response,"usage",None) else None}

def run_tests(task_id, workspace, docker=True):
    test_file = ROOT / "tests_hidden" / f"{task_id.lower()}_test.py"
    if docker and shutil.which("docker"):
        cmd = ["docker","run","--rm","--network","none",
               "--memory","512m","--cpus","1",
               "-v",f"{workspace.resolve()}:/workspace:ro",
               "-v",f"{test_file.resolve()}:/grader/test_hidden.py:ro",
               "-w","/workspace","-e","PYTHONPATH=/workspace","codeagent-failurebench:latest",
               "pytest","-q","/grader/test_hidden.py"]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            return p.returncode == 0, p.stdout, p.stderr, "docker"
        except subprocess.TimeoutExpired as e:
            return False, e.stdout or "", "TIMEOUT", "docker"
    # Local fallback is for development only; not a security boundary.
    env = os.environ.copy()
    env["PYTHONPATH"] = str(workspace)
    cmd = ["python","-m","pytest","-q",str(test_file)]
    try:
        p = subprocess.run(cmd, cwd=workspace, env=env, capture_output=True, text=True, timeout=30)
        return p.returncode == 0, p.stdout, p.stderr, "local"
    except subprocess.TimeoutExpired as e:
        return False, e.stdout or "", "TIMEOUT", "local"

def classify_failure(stdout, stderr, passed):
    if passed: return "none"
    combined = (stdout or "") + "\n" + (stderr or "")
    if "TIMEOUT" in combined: return "timeout"
    if "ModuleNotFoundError" in combined or "ImportError" in combined: return "environment_or_import_failure"
    if "SyntaxError" in combined or "IndentationError" in combined: return "invalid_code"
    if "AssertionError" in combined or "failed" in combined: return "implementation_or_edge_case_failure"
    if "ZeroDivisionError" in combined or "TypeError" in combined or "KeyError" in combined: return "runtime_error"
    return "unknown_failure"

def run_benchmark(task_id, mode="api", model=None, base_url=None, docker=True):
    task = get_task(task_id)
    workspace, run_id = create_workspace(task_id)
    trajectory = Trajectory(run_id)
    start = time.time()
    trajectory.log("task_started", task_id=task_id, issue=task["issue"])
    try:
        trajectory.log("agent_inspect", file="solution.py")
        answer, meta = get_agent_patch(task, workspace, mode, model, base_url)
        trajectory.log("agent_response_received", metadata=meta)
        if not answer.strip():
            raise RuntimeError("Agent returned an empty response.")
        (workspace / "solution.py").write_text(answer)
        trajectory.log("patch_applied", file="solution.py")
        passed, stdout, stderr, runner = run_tests(task_id, workspace, docker=docker)
        elapsed = round(time.time()-start, 3)
        failure = classify_failure(stdout, stderr, passed)
        result = {
            "benchmark":"CodeAgent-FailureBench",
            "run_id":run_id,
            "task_id":task_id,
            "function":task["function"],
            "status":"PASSED" if passed else "FAILED",
            "score":100 if passed else 0,
            "failure_category":failure,
            "execution_seconds":elapsed,
            "runner":runner,
            "stdout":stdout,
            "stderr":stderr,
            "workspace":str(workspace)
        }
        trajectory.log("evaluation_completed", status=result["status"],
                       failure_category=failure, execution_seconds=elapsed)
        report = ROOT / "reports" / f"{run_id}_result.json"
        report.write_text(json.dumps(result, indent=2))
        result["report"] = str(report)
        result["trajectory"] = str(trajectory.path)
        return result
    except Exception as exc:
        trajectory.log("run_error", error=str(exc))
        raise

def list_tasks():
    return [{"task_id":t["task_id"],"function":t["function"],"issue":t["issue"]} for t in TASKS]
