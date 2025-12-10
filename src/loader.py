from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, List

from errors import DataLoadingError
from models import Employee


class EmployeeCSVLoader:
    def load_many(self, files: Iterable[str]) -> List[Employee]:
        employees: list[Employee] = []
        for file_path in files:
            employees.extend(self._load_file(Path(file_path)))
        return employees

    def _load_file(self, path: Path) -> list[Employee]:
        if not path.exists():
            raise DataLoadingError(f"File not found: {path}")

        try:
            with path.open(newline="", encoding="utf-8") as csv_file:
                reader = csv.DictReader(csv_file)
                return [self._row_to_employee(row, path) for row in reader]
        except OSError as exc:
            raise DataLoadingError(f"Cannot read file {path}: {exc}") from exc

    def _parse_skills(self, skills_raw: str | None) -> list[str]:
        if skills_raw is None:
            return []
        return [skill.strip() for skill in skills_raw.split(",") if skill.strip()]

    def _row_to_employee(self, row: dict[str, str], path: Path) -> Employee:
        try:
            return Employee(
                name=row["name"],
                position=row["position"],
                completed_tasks=int(row["completed_tasks"]),
                performance=float(row["performance"]),
                skills=self._parse_skills(row.get("skills")),
                team=row.get("team", ""),
                experience_years=int(row["experience_years"]),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise DataLoadingError(
                f"Invalid data in file {path}: {exc}"
            ) from exc
