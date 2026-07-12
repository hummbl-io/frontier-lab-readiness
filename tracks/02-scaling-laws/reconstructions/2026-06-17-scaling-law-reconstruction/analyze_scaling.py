"""
Analyze scaling-law sweep results.

Fits power laws of the form:
    Loss(N, D) = E + A / N^alpha + B / D^beta

Where N = parameters, D = training tokens.
"""

import json
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit


def load_sweep_results(sweep_dir):
    """Load all sweep JSON files."""
    results = []
    for f in sorted(Path(sweep_dir).glob("sweep_*.json")):
        if f.name == "sweep_summary.json":
            continue
        with open(f) as fh:
            data = json.load(fh)
        # Only keep runs that had eval data (best_val_loss < inf)
        if data["best_val_loss"] != float("inf"):
            results.append({
                "n_params": data["n_params"],
                "train_tokens": data["train_tokens"],
                "best_val_loss": data["best_val_loss"],
                "size_label": f.stem.split("_")[1],
            })
    return results


def fit_scaling_law(results):
    """Fit Loss = E + A/N^alpha + B/D^beta."""
    N = np.array([r["n_params"] for r in results])
    D = np.array([r["train_tokens"] for r in results])
    L = np.array([r["best_val_loss"] for r in results])

    # Standard form: L = E + A * N^{-alpha} + B * D^{-beta}
    def model(x, E, A, alpha, B, beta):
        N_, D_ = x[:, 0], x[:, 1]
        return E + A * N_ ** (-alpha) + B * D_ ** (-beta)

    xdata = np.column_stack([N, D])
    # Initial guess: E ~ min loss, A ~ 1, alpha ~ 0.3, B ~ 1, beta ~ 0.3
    p0 = [L.min(), 1.0, 0.3, 1.0, 0.3]
    # Bounds to keep exponents positive and reasonable
    bounds = ([0, 0, 0.01, 0, 0.01], [10, 100, 2.0, 100, 2.0])

    try:
        popt, pcov = curve_fit(model, xdata, L, p0=p0, bounds=bounds, maxfev=10000)
        E, A, alpha, B, beta = popt
        return {
            "E": float(E),
            "A": float(A),
            "alpha": float(alpha),
            "B": float(B),
            "beta": float(beta),
            "rmse": float(np.sqrt(np.mean((model(xdata, *popt) - L) ** 2))),
            "r_squared": float(1 - np.sum((model(xdata, *popt) - L) ** 2) / np.sum((L - L.mean()) ** 2)),
        }
    except Exception as e:
        return {"error": str(e)}


def analyze_fixed_tokens(results, target_tokens, tolerance=0.1):
    """Extract loss vs. params for a fixed token count."""
    subset = [r for r in results if abs(r["train_tokens"] - target_tokens) < target_tokens * tolerance]
    subset = sorted(subset, key=lambda r: r["n_params"])
    if len(subset) < 2:
        return None
    N = np.array([r["n_params"] for r in subset])
    L = np.array([r["best_val_loss"] for r in subset])
    # Fit L = E + A * N^{-alpha}
    def powerlaw(N_, E, A, alpha):
        return E + A * N_ ** (-alpha)
    try:
        popt, _ = curve_fit(powerlaw, N, L, p0=[L.min(), 1.0, 0.3], bounds=([0, 0, 0.01], [10, 100, 2.0]))
        E, A, alpha = popt
        pred = powerlaw(N, *popt)
        return {
            "tokens": target_tokens,
            "E": float(E),
            "A": float(A),
            "alpha": float(alpha),
            "rmse": float(np.sqrt(np.mean((pred - L) ** 2))),
            "N": N.tolist(),
            "L": L.tolist(),
            "pred": pred.tolist(),
        }
    except Exception as e:
        return {"error": str(e)}


def analyze_fixed_params(results, target_params):
    """Extract loss vs. tokens for a fixed param count."""
    subset = [r for r in results if abs(r["n_params"] - target_params) < target_params * 0.1]
    subset = sorted(subset, key=lambda r: r["train_tokens"])
    if len(subset) < 2:
        return None
    D = np.array([r["train_tokens"] for r in subset])
    L = np.array([r["best_val_loss"] for r in subset])
    def powerlaw(D_, E, B, beta):
        return E + B * D_ ** (-beta)
    try:
        popt, _ = curve_fit(powerlaw, D, L, p0=[L.min(), 1.0, 0.3], bounds=([0, 0, 0.01], [10, 100, 2.0]))
        E, B, beta = popt
        pred = powerlaw(D, *popt)
        return {
            "params": int(target_params),
            "E": float(E),
            "B": float(B),
            "beta": float(beta),
            "rmse": float(np.sqrt(np.mean((pred - L) ** 2))),
            "D": D.tolist(),
            "L": L.tolist(),
            "pred": pred.tolist(),
        }
    except Exception as e:
        return {"error": str(e)}


def main():
    sweep_dir = Path("sweep")
    results = load_sweep_results(sweep_dir)
    print(f"Loaded {len(results)} valid sweep results\n")

    # Full scaling law fit
    print("=== Full scaling law fit: Loss = E + A/N^alpha + B/D^beta ===")
    fit = fit_scaling_law(results)
    if "error" in fit:
        print(f"Fit failed: {fit['error']}")
    else:
        print(f"E     = {fit['E']:.6f}")
        print(f"A     = {fit['A']:.6f}")
        print(f"alpha = {fit['alpha']:.4f}")
        print(f"B     = {fit['B']:.6f}")
        print(f"beta  = {fit['beta']:.4f}")
        print(f"RMSE  = {fit['rmse']:.4f}")
        print(f"R^2   = {fit['r_squared']:.4f}")

    # Fixed-token analysis
    print("\n=== Loss vs. Parameters (fixed tokens) ===")
    for tokens in [2_000_000, 4_000_000]:
        analysis = analyze_fixed_tokens(results, tokens)
        if analysis and "error" not in analysis:
            print(f"\nTokens = {tokens:,}:")
            print(f"  E     = {analysis['E']:.6f}")
            print(f"  A     = {analysis['A']:.6f}")
            print(f"  alpha = {analysis['alpha']:.4f}")
            print(f"  RMSE  = {analysis['rmse']:.4f}")
            print(f"  Data:  {list(zip(analysis['N'], analysis['L']))}")

    # Fixed-params analysis
    print("\n=== Loss vs. Tokens (fixed params) ===")
    for params in [166529, 3225153]:
        analysis = analyze_fixed_params(results, params)
        if analysis and "error" not in analysis:
            print(f"\nParams ~ {params:,}:")
            print(f"  E     = {analysis['E']:.6f}")
            print(f"  B     = {analysis['B']:.6f}")
            print(f"  beta  = {analysis['beta']:.4f}")
            print(f"  RMSE  = {analysis['rmse']:.4f}")
            print(f"  Data:  {list(zip(analysis['D'], analysis['L']))}")

    # Save full analysis
    output = {
        "full_fit": fit,
        "fixed_token_2M": analyze_fixed_tokens(results, 2_000_000),
        "fixed_token_4M": analyze_fixed_tokens(results, 4_000_000),
        "fixed_params_166K": analyze_fixed_params(results, 166529),
        "fixed_params_3M": analyze_fixed_params(results, 3225153),
        "raw_results": results,
    }
    with open("scaling_analysis.json", "w") as f:
        json.dump(output, f, indent=2)
    print("\nAnalysis saved to scaling_analysis.json")


if __name__ == "__main__":
    main()
