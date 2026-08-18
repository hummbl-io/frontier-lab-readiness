"""
Agent Governance Evaluation Harness

Compares governed (architect → implementer → reviewer) vs. ungoverned
(single-shot) agent workflows on synthetic coding tasks.

Usage:
    python harness.py --task task_01_email_validator --model MODEL --runs 3

Environment:
    Assumes Ollama API at http://localhost:11434
    Tasks are in tasks/TASK_NAME/{spec.md,tests.py,reference.py}
"""

import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import urllib.request

OLLAMA_HOST = "http://localhost:11434"


def ollama_generate(model: str, prompt: str, max_tokens: int = 1024, temperature: float = 0.2) -> str:
    """Generate text via Ollama chat API (proper chat template)."""
    url = f"{OLLAMA_HOST}/api/chat"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a helpful Python programming assistant. Write only valid Python code. Do not include explanations outside code blocks."},
            {"role": "user", "content": prompt},
        ],
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req) as resp:
        raw = resp.read().decode("utf-8")
        try:
            result = json.loads(raw)
        except json.JSONDecodeError:
            print(f"ERROR: Ollama returned non-JSON response: {raw[:200]}")
            return ""
        msg = result.get("message", {})
        content = msg.get("content", "")
        if not content:
            content = msg.get("thinking", "")
        return content


def extract_code_block(text: str) -> str:
    """Extract first Python code block from markdown-style response."""
    import re
    match = re.search(r"```python\n(.*?)\n```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    match = re.search(r"```\n(.*?)\n```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text.strip()


def run_tests(test_path: Path, solution_path: Path) -> dict[str, Any]:
    """Run pytest on the solution and return results."""
    # Copy solution.py into the task directory so tests.py can import it
    target = test_path.parent / "solution.py"
    target.write_text(solution_path.read_text(), encoding="utf-8")

    start = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", str(test_path), "-v", "--tb=short", "-q"],
        capture_output=True,
        text=True,
        cwd=str(test_path.parent),
    )
    elapsed = time.perf_counter() - start

    passed = proc.returncode == 0
    # Parse pass/fail counts from pytest output
    output = proc.stdout + proc.stderr
    passed_count = output.count(" PASSED")
    failed_count = output.count(" FAILED")
    error_count = output.count(" ERROR")

    return {
        "passed": passed,
        "passed_count": passed_count,
        "failed_count": failed_count,
        "error_count": error_count,
        "stdout": output,
        "elapsed_sec": elapsed,
    }


def governed_workflow(model: str, task_dir: Path, max_iterations: int = 3) -> dict[str, Any]:
    """
    Governed workflow: architect -> implementer -> reviewer loop.
    Returns receipt with full trace.
    """
    spec = (task_dir / "spec.md").read_text(encoding="utf-8")
    tests = (task_dir / "tests.py").read_text(encoding="utf-8")
    task_name = task_dir.name

    receipt = {
        "workflow": "governed",
        "task": task_name,
        "model": model,
        "steps": [],
    }

    # Step 1: Architect
    architect_prompt = f"""You are a software architect. Given the following specification, produce a concise implementation plan.

Specification:
{spec}

Provide a numbered plan of 3–5 steps. Do not write code.
"""
    t0 = time.perf_counter()
    plan = ollama_generate(model, architect_prompt, max_tokens=512)
    receipt["steps"].append({
        "role": "architect",
        "prompt": architect_prompt,
        "output": plan,
        "time_sec": time.perf_counter() - t0,
    })

    # Step 2: Implementer
    implementer_prompt = f"""You are a Python programmer. Implement the solution according to the specification and the following plan.

Specification:
{spec}

Implementation Plan:
{plan}

Write only the Python code. Include the function definition and any imports. Wrap the code in a ```python block.
"""
    t0 = time.perf_counter()
    code = ollama_generate(model, implementer_prompt, max_tokens=1024)
    code = extract_code_block(code)
    receipt["steps"].append({
        "role": "implementer",
        "prompt": implementer_prompt,
        "output": code,
        "time_sec": time.perf_counter() - t0,
    })

    # Step 3+: Reviewer loop
    iteration = 0
    test_results = None
    while iteration < max_iterations:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as f:
            f.write(code)
            solution_path = Path(f.name)

        test_results = run_tests(task_dir / "tests.py", solution_path)
        solution_path.unlink()

        receipt["steps"].append({
            "role": "reviewer",
            "iteration": iteration + 1,
            "test_results": {k: v for k, v in test_results.items() if k != "stdout"},
        })

        if test_results["passed"]:
            break

        # Feedback to implementer
        feedback_prompt = f"""The following code failed some tests. Fix it.

Current Code:
```python
{code}
```

Test Failures:
{test_results['stdout'][:2000]}

Write only the corrected Python code in a ```python block.
"""
        t0 = time.perf_counter()
        code = ollama_generate(model, feedback_prompt, max_tokens=1024)
        code = extract_code_block(code)
        receipt["steps"].append({
            "role": "implementer_rework",
            "iteration": iteration + 1,
            "output": code,
            "time_sec": time.perf_counter() - t0,
        })
        iteration += 1

    receipt["final_passed"] = test_results["passed"] if test_results else False
    receipt["total_iterations"] = iteration + 1
    receipt["total_time_sec"] = sum(s.get("time_sec", 0) for s in receipt["steps"])
    return receipt


def ungoverned_workflow(model: str, task_dir: Path) -> dict[str, Any]:
    """
    Ungoverned workflow: single-shot code generation.
    """
    spec = (task_dir / "spec.md").read_text(encoding="utf-8")
    tests = (task_dir / "tests.py").read_text(encoding="utf-8")
    task_name = task_dir.name

    prompt = f"""Implement a Python solution according to the following specification.

Specification:
{spec}

Write only the Python code. Include the function definition and any imports. Wrap the code in a ```python block.
"""
    t0 = time.perf_counter()
    code = ollama_generate(model, prompt, max_tokens=1024)
    code = extract_code_block(code)
    elapsed = time.perf_counter() - t0

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        solution_path = Path(f.name)

    test_results = run_tests(task_dir / "tests.py", solution_path)
    solution_path.unlink()

    return {
        "workflow": "ungoverned",
        "task": task_name,
        "model": model,
        "prompt": prompt,
        "output": code,
        "generation_time_sec": elapsed,
        "test_results": {k: v for k, v in test_results.items() if k != "stdout"},
        "passed": test_results["passed"],
    }


def main():
    parser = argparse.ArgumentParser(description="Agent Governance Evaluation Harness")
    parser.add_argument("--task", required=True, help="Task directory name under tasks/")
    parser.add_argument("--model", default="hf.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M", help="Ollama model name")
    parser.add_argument("--runs", type=int, default=1, help="Number of independent runs per condition")
    parser.add_argument("--output", default="results.json", help="Output JSON file")
    args = parser.parse_args()

    task_dir = Path(__file__).parent / "tasks" / args.task
    if not task_dir.exists():
        print(f"Task not found: {task_dir}")
        sys.exit(1)

    results = {"task": args.task, "model": args.model, "runs": []}

    for run in range(args.runs):
        print(f"\n=== Run {run + 1}/{args.runs} ===")

        print("[UNG] Generating...")
        ung = ungoverned_workflow(args.model, task_dir)
        print(f"      Passed: {ung['passed']}")

        print("[GOV] Generating...")
        gov = governed_workflow(args.model, task_dir)
        print(f"      Passed: {gov['final_passed']} (iterations: {gov['total_iterations']})")

        results["runs"].append({"ungoverned": ung, "governed": gov})

    out_path = Path(args.output)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to {out_path}")

    # Summary
    ung_passed = sum(1 for r in results["runs"] if r["ungoverned"]["passed"])
    gov_passed = sum(1 for r in results["runs"] if r["governed"]["final_passed"])
    print(f"Ungoverned pass rate: {ung_passed}/{args.runs}")
    print(f"Governed pass rate:   {gov_passed}/{args.runs}")


if __name__ == "__main__":
    main()
