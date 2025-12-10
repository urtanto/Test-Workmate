from pathlib import Path

import pytest

from cli import run_report
from errors import DataLoadingError, ReportNotFoundError
from loader import EmployeeCSVLoader
from models import Employee
from reports.performance import PerformanceReport


def test_employee_loader_reads_multiple_files(tmp_path: Path) -> None:
    file1 = tmp_path / "employees1.csv"
    file2 = tmp_path / "employees2.csv"
    file1.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alice,Backend Developer,10,4.5,Python,API,3\n",
        encoding="utf-8",
    )
    file2.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Bob,Frontend Developer,12,4.0,JS,Web,2\n",
        encoding="utf-8",
    )

    loader = EmployeeCSVLoader()
    employees = loader.load_many([str(file1), str(file2)])

    assert len(employees) == 2
    assert employees[0].name == "Alice"
    assert employees[1].position == "Frontend Developer"
    assert employees[0].skills == ["Python"]


def test_performance_report_computes_sorted_averages() -> None:
    employees = [
        Employee(
            name="A",
            position="Backend",
            completed_tasks=1,
            performance=5.0,
            skills=[],
            team="",
            experience_years=1,
        ),
        Employee(
            name="B",
            position="Backend",
            completed_tasks=1,
            performance=4.0,
            skills=[],
            team="",
            experience_years=1,
        ),
        Employee(
            name="C",
            position="Frontend",
            completed_tasks=1,
            performance=4.0,
            skills=[],
            team="",
            experience_years=1,
        ),
    ]

    report = PerformanceReport()
    result = report.generate(employees)

    assert result.headers == ["position", "average_performance"]
    assert result.rows == [["Backend", 4.5], ["Frontend", 4.0]]


def test_run_report_renders_table(tmp_path: Path) -> None:
    file_path = tmp_path / "employees.csv"
    file_path.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alice,Backend Developer,10,4.5,Python,API,3\n"
        "Bob,Frontend Developer,12,4.0,JS,Web,2\n",
        encoding="utf-8",
    )

    output = run_report(files=[str(file_path)], report_name="performance")

    assert "Backend Developer" in output
    assert "Frontend Developer" in output
    assert "average_performance" in output


def test_unknown_report_is_rejected(tmp_path: Path) -> None:
    file_path = tmp_path / "employees.csv"
    file_path.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alice,Backend Developer,10,4.5,Python,API,3\n",
        encoding="utf-8",
    )

    with pytest.raises(ReportNotFoundError):
        run_report(files=[str(file_path)], report_name="unknown")


def test_missing_file_raises_error() -> None:
    loader = EmployeeCSVLoader()
    with pytest.raises(DataLoadingError):
        loader.load_many(["/no/such/file.csv"])
