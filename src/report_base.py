from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

from models import Employee


@dataclass(frozen=True)
class ReportResult:
    headers: List[str]
    rows: List[List[object]]


class Report(ABC):
    name: str

    @abstractmethod
    def generate(self, employees: List[Employee]) -> ReportResult:
        ...


class ReportRegistry:
    def __init__(self) -> None:
        self._reports: dict[str, Report] = {}

    def register(self, report: Report) -> None:
        self._reports[report.name] = report

    def get(self, name: str) -> Report:
        from errors import ReportNotFoundError

        try:
            return self._reports[name]
        except KeyError as exc:
            available = ", ".join(self.available()) or "none"
            raise ReportNotFoundError(
                f"Unknown report '{name}'. Available reports: {available}."
            ) from exc

    def available(self) -> List[str]:
        return sorted(self._reports.keys())
