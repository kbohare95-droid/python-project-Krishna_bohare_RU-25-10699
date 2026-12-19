"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.2 - University Employee & Payroll System
"""


class Employee:
    """Base class for all university employees."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"{self.emp_id:<8} | {self.name:<18} | {self.department:<15} | "
            f"{self.__class__.__name__:<17} | INR {self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff with HRA, DA, and performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 0.20,
        da_pct: float = 0.12,
        bonus: float = 5000.0,
    ):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    """Visiting/part-time staff compensated by hourly rate × hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ):
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    """Student/research intern paid a fixed stipend scaled by attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        fixed_stipend: float,
        attendance_factor: float,
    ):
        super().__init__(emp_id, name, department, base_salary=fixed_stipend)
        self.attendance_factor = max(0.0, min(1.0, float(attendance_factor)))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def generate_payroll_report(employees: list) -> None:
    """Polymorphically compute and print monthly payroll across mixed employee objects."""
    print("=" * 84)
    print("                UNIVERSITY MONTHLY PAYROLL REPORT")
    print("=" * 84)
    print(f"{'Emp ID':<8} | {'Name':<18} | {'Department':<15} | {'Role Type':<17} | {'Net Pay':>14}")
    print("-" * 84)

    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 84)
    print(f"{'Total Employees Processed: ' + str(len(employees)):<65} | INR {total_expenditure:>10,.2f}")
    print("=" * 84)


def main() -> None:
    staff = [
        FullTimeEmployee("EMP101", "Dr. Meera Verma", "CSE", 65000, hra_pct=0.20, da_pct=0.15, bonus=8000),
        FullTimeEmployee("EMP102", "Prof. Rohan Iyer", "Cybersecurity", 58000, hra_pct=0.20, da_pct=0.12, bonus=6000),
        PartTimeEmployee("EMP201", "Sneha Kulkarni", "Data Science", hourly_rate=950, hours_worked=36),
        PartTimeEmployee("EMP202", "Vikram Joshi", "Mathematics", hourly_rate=800, hours_worked=28),
        Intern("INT301", "Krishna Bohare", "Cybersecurity", fixed_stipend=15000, attendance_factor=0.96),
        Intern("INT302", "Ananya Patel", "AI Lab", fixed_stipend=12000, attendance_factor=0.88),
    ]
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()
