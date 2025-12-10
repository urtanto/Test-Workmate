from __future__ import annotations

from tabulate import tabulate

from report_base import ReportResult


class TableRenderer:
    def render(self, result: ReportResult) -> str:
        return tabulate(result.rows, headers=result.headers, tablefmt="github")
