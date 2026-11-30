import argparse, json
from .core import list_tasks, run_benchmark

def main():
    parser = argparse.ArgumentParser(description="CodeAgent-FailureBench")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List the 20 benchmark tasks")
    run = sub.add_parser("run", help="Run one benchmark task")
    run.add_argument("--task", required=True, help="For example PY-001")
    run.add_argument("--mode", choices=["api","manual"], default="api")
    run.add_argument("--model", default=None)
    run.add_argument("--base-url", default=None)
    run.add_argument("--no-docker", action="store_true", help="Local development only; not sandboxed")
    args = parser.parse_args()
    if args.command == "list":
        print(json.dumps(list_tasks(), indent=2))
    else:
        result = run_benchmark(args.task, mode=args.mode, model=args.model,
                               base_url=args.base_url, docker=not args.no_docker)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
