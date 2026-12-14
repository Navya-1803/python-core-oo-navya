"""Revise salaries for Engineering department employees."""

from typing import TypedDict


class Employee(TypedDict):
    """Represent an employee record."""

    dept: str
    salary: int


def revise_salaries(employees: dict[str, Employee]) -> dict[str, int]:
    """Return revised salaries for Engineering employees."""

    return {
        name: round(details["salary"] * 1.10)
        for name, details in employees.items()
        if details["dept"] == "Eng"
    }


def main() -> None:
    """Run the department-wise salary revision example."""

    employees: dict[str, Employee] = {
        "Asha": {"dept": "Eng", "salary": 80000},
        "Ravi": {"dept": "HR", "salary": 50000},
        "Meena": {"dept": "Eng", "salary": 90000},
    }

    revised_salaries = revise_salaries(employees)

    print("Revised salaries:", revised_salaries)


if __name__ == "__main__":
    main()