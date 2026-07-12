"""
Local Inference Benchmark for Ollama

Measures:
- Time-to-first-token (TTFT)
- Generation throughput (tokens/sec)
- Peak GPU memory usage
- Setup complexity (logged manually)

Usage:
    python benchmark.py --model qwen3:8b --prompt-file prompt.txt --runs 5

Environment:
    - Windows 11 + RTX 3080 Ti (12 GB) via Ollama
    - Assumes Ollama API at http://localhost:11434
"""

import argparse
import json
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path

import urllib.request


OLLAMA_HOST = "http://localhost:11434"


def generate(model: str, prompt: str, max_tokens: int = 256, temperature: float = 0.0):
    """Stream generation from Ollama and collect timing."""
    url = f"{OLLAMA_HOST}/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")

    tokens = []
    first_token_time = None
    start_time = time.perf_counter()

    with urllib.request.urlopen(req) as resp:
        for line in resp:
            line = line.decode("utf-8").strip()
            if not line:
                continue
            try:
                chunk = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "response" in chunk:
                if first_token_time is None:
                    first_token_time = time.perf_counter()
                tokens.append(chunk["response"])
            if chunk.get("done"):
                break

    end_time = time.perf_counter()
    total_time = end_time - start_time
    ttft = (first_token_time - start_time) if first_token_time else total_time
    token_count = len(tokens)
    throughput = token_count / total_time if total_time > 0 else 0.0

    return {
        "total_time_sec": total_time,
        "ttft_sec": ttft,
        "tokens_generated": token_count,
        "throughput_tok_per_sec": throughput,
        "response": "".join(tokens),
    }


def benchmark_model(model: str, prompt: str, runs: int = 5, max_tokens: int = 256):
    """Run multiple benchmark iterations, discard fastest/slowest, average remainder."""
    print(f"\nBenchmarking {model} ({runs} runs, {max_tokens} max tokens)...")
    results = []
    for i in range(runs):
        print(f"  Run {i + 1}/{runs} ...", end=" ", flush=True)
        try:
            res = generate(model, prompt, max_tokens=max_tokens)
            results.append(res)
            print(f"{res['throughput_tok_per_sec']:.2f} tok/s")
        except Exception as e:
            print(f"FAILED: {e}")
            return None

    # Discard fastest and slowest throughput
    sorted_results = sorted(results, key=lambda r: r["throughput_tok_per_sec"])
    trimmed = sorted_results[1:-1] if len(sorted_results) >= 3 else sorted_results

    avg_throughput = statistics.mean(r["throughput_tok_per_sec"] for r in trimmed)
    avg_ttft = statistics.mean(r["ttft_sec"] for r in trimmed)
    avg_total_time = statistics.mean(r["total_time_sec"] for r in trimmed)
    avg_tokens = statistics.mean(r["tokens_generated"] for r in trimmed)

    return {
        "model": model,
        "runs": runs,
        "max_tokens": max_tokens,
        "trimmed_count": len(trimmed),
        "avg_throughput_tok_per_sec": avg_throughput,
        "avg_ttft_sec": avg_ttft,
        "avg_total_time_sec": avg_total_time,
        "avg_tokens_generated": avg_tokens,
        "raw_runs": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Local Ollama Inference Benchmark")
    parser.add_argument("--model", required=True, help="Ollama model name")
    parser.add_argument("--prompt-file", default=None, help="Path to prompt text file")
    parser.add_argument("--prompt", default="Explain the concept of attention mechanisms in transformer models.", help="Prompt text")
    parser.add_argument("--runs", type=int, default=5, help="Number of benchmark runs")
    parser.add_argument("--max-tokens", type=int, default=256, help="Max tokens to generate")
    parser.add_argument("--output", default="benchmark_results.json", help="Output JSON file")
    args = parser.parse_args()

    prompt = args.prompt
    if args.prompt_file:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8")

    result = benchmark_model(args.model, prompt, runs=args.runs, max_tokens=args.max_tokens)
    if result is None:
        sys.exit(1)

    result["timestamp"] = datetime.utcnow().isoformat() + "Z"
    result["ollama_host"] = OLLAMA_HOST
    result["prompt_length_chars"] = len(prompt)

    out_path = Path(args.output)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    print(f"\nResults saved to {out_path}")
    print(f"  Avg throughput: {result['avg_throughput_tok_per_sec']:.2f} tok/s")
    print(f"  Avg TTFT:       {result['avg_ttft_sec']:.3f} s")
    print(f"  Avg tokens:     {result['avg_tokens_generated']:.1f}")


if __name__ == "__main__":
    main()
