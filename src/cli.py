from __future__ import annotations

import argparse
import sys
from typing import List, Sequence

from errors import DataLoadingError, ReportNotFoundError
from loader import EmployeeCSVLoader
from renderer import TableRenderer
from report_base import ReportRegistry
from reports.performance import PerformanceReport


def build_registry() -> ReportRegistry:
    registry = ReportRegistry()
    registry.register(PerformanceReport())
    return registry


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate reports from employee CSV files."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with employee data.",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Report name to generate (e.g. 'performance').",
    )
    return parser.parse_args(argv)


def run_report(files: List[str], report_name: str) -> str:
    loader = EmployeeCSVLoader()
    employees = loader.load_many(files)

    registry = build_registry()
    report = registry.get(report_name)

    result = report.generate(employees)
    return TableRenderer().render(result)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        output = run_report(files=args.files, report_name=args.report)
    except (DataLoadingError, ReportNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(output)
    return 0
