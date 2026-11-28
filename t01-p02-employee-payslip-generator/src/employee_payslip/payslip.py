"""Generate employee payslips."""


def calculate_payslip(
    name: str,
    basic_salary: float,
    hra_percentage: float,
    pf_percentage: float,
) -> dict[str, str | float]:
    """Calculate gross salary, PF deduction, and net pay."""

    hra = basic_salary * hra_percentage / 100
    gross_salary = basic_salary + hra

    pf = basic_salary * pf_percentage / 100

    net_pay = gross_salary - pf

    return {
        "name": name,
        "gross_salary": gross_salary,
        "pf": pf,
        "net_pay": net_pay,
    }


def print_payslip(payslip: dict[str, str | float]) -> None:
    """Print the employee payslip."""

    print(f"Employee : {payslip['name']}")
    print(f"Gross    : {payslip['gross_salary']:.2f}")
    print(f"PF       : {payslip['pf']:.2f}")
    print(f"Net pay  : {payslip['net_pay']:.2f}")


def main() -> None:
    """Read employee details and display the payslip."""

    name = input("Employee name: ")
    basic_salary = float(input("Basic salary: "))
    hra_percentage = float(input("HRA percentage: "))
    pf_percentage = float(input("PF percentage: "))

    payslip = calculate_payslip(
        name,
        basic_salary,
        hra_percentage,
        pf_percentage,
    )

    print_payslip(payslip)


if __name__ == "__main__":
    main()