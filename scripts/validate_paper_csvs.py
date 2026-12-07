from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from odgs_sparse_demo.metrics import deployment_summary  # noqa: E402
from odgs_sparse_demo.schemas import validate_directory  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate local CSV schemas, denominators, and task scope."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--data",
        type=Path,
        help="Path to a private local result-record directory.",
    )
    mode.add_argument("--deployment", type=Path, help="Summarize a local Table 6 trial CSV.")
    args = parser.parse_args()
    if args.deployment:
        print(json.dumps(deployment_summary(pd.read_csv(args.deployment)), indent=2))
        return

    report = validate_directory(args.data)
    if report:
        for filename, errors in report.items():
            for error in errors:
                print(f"[ERROR] {filename}: {error}")
        raise SystemExit(1)
    print(f"OK: schemas, rollout denominators, and task scope are valid in {args.data}")


if __name__ == "__main__":
    main()
