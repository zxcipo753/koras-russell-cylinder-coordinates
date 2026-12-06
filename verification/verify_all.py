"""Run the four symbolic checks serially and retain their complete output."""

from pathlib import Path
import platform
import subprocess
import sys

import sympy


CHECKS = (
    "check_cuspidal_projection.py",
    "check_section.py",
    "check_slice.py",
    "check_stable_chart.py",
)


def main():
    verification = Path(__file__).resolve().parent
    results = verification.parent / "results"
    results.mkdir(exist_ok=True)
    for filename in CHECKS:
        run = subprocess.run(
            [sys.executable, "-I", "-B", filename],
            cwd=verification,
            capture_output=True,
        )
        header = (
            f"Script: {filename}\n"
            f"Python: {platform.python_version()}\n"
            f"SymPy: {sympy.__version__}\n"
            f"Exit code: {run.returncode}\n"
            f"Standard output ({len(run.stdout)} bytes):\n"
        ).encode()
        stderr_header = f"Standard error ({len(run.stderr)} bytes):\n".encode()
        receipt = results / Path(filename).with_suffix(".txt")
        receipt.write_bytes(header + run.stdout + stderr_header + run.stderr)
        print(f"{filename}  exit {run.returncode}", flush=True)
        if run.returncode:
            return run.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
