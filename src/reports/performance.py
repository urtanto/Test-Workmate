from __future__ import annotations

from collections import defaultdict
from typing import List

from models import Employee
from report_base import Report, ReportResult


class PerformanceReport(Report):
    name = "performance"

    def generate(self, employees: List[Employee]) -> ReportResult:
        if not employees:
            return ReportResult(headers=["position", "average_performance"], rows=[])

        totals: dict[str, list[float]] = defaultdict(list)
        for employee in employees:
            totals[employee.position].append(employee.performance)

        rows = []
        for position, performances in totals.items():
            average = sum(performances) / len(performances)
            rows.append([position, round(average, 2)])

        rows.sort(key=lambda row: row[1], reverse=True)
        return ReportResult(headers=["position", "average_performance"], rows=rows)
