"""Check the Git index without printing matching text or repository paths."""

import os
import subprocess
import sys


# Keep this a narrow screen for common credential formats. Review is still required.
CHECKS = {
    "possible credential": (
        r"ghp_[0-9a-zA-Z]{36}|sk-[0-9a-zA-Z]{48}|AKIA[0-9A-Z]{16}"
        r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    ),
    "merge conflict marker": r"^(<{7}|>{7}|={7})([[:space:]]|$)",
}


def main() -> int:
    failed = False
    try:
        for label, pattern in CHECKS.items():
            # Read staged blobs directly. No working-tree filters or symlink traversal.
            result = subprocess.run(
                ["git", "grep", "--cached", "--no-textconv", "-a", "-l", "-E", "-e", pattern, "--", ":/"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                env={**os.environ, "LC_ALL": "C"},
            )
            if result.returncode == 0:
                print(f"Check failed ({label}). Review staged files locally.", file=sys.stderr)
                failed = True
            elif result.returncode != 1:
                raise RuntimeError("git grep failed")

        sizes = subprocess.check_output(
            ["git", "ls-files", "--format=%(objectsize)", "--", ":/"], stderr=subprocess.DEVNULL
        )
        # Git reports '-' for submodules.
        large = sum(int(size) > 1024 * 1024 for size in sizes.splitlines() if size != b"-")
        if large:
            print(f"::warning::{large} tracked file(s) exceed 1 MiB.")
    except (OSError, RuntimeError, subprocess.CalledProcessError, ValueError):
        print("Could not inspect the Git index. Check the checkout and Git version.", file=sys.stderr)
        return 2
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
