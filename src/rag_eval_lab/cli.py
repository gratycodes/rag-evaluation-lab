from __future__ import annotations

import argparse
import json

from .dataset import load_dataset
from .report import build_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a RAG dataset.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    evaluate = subparsers.add_parser("evaluate")
    evaluate.add_argument("dataset_path")

    args = parser.parse_args()

    if args.command == "evaluate":
        cases = load_dataset(args.dataset_path)
        report = build_report(cases)
        print(json.dumps(report.to_dict(), indent=2))


if __name__ == "__main__":
    main()

