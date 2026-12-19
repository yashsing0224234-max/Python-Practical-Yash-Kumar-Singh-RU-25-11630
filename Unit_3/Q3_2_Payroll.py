# Yash Kumar Singh | RU-25-11630 | Unit 3 | Question 3.2
"""Monthly payroll report using method overriding."""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        kind = type(self).__name__
        salary = self.calculate_salary()
        return (f"{self.emp_id:<6} {self.name:<10} {self.department:<12} "
                f"{kind:<20} Rs {salary:>10,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        if not 0 <= attendance <= 1:
            raise ValueError("Attendance must be between 0 and 1.")
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance


def payroll_report(employees):
    print("MONTHLY UNIVERSITY PAYROLL (INR)")
    print(f"{'ID':<6} {'Name':<10} {'Department':<12} {'Type':<20} {'Salary':>13}")
    for employee in employees:
        print(employee.display_info())
    total = sum(employee.calculate_salary() for employee in employees)
    print(f"Total expenditure: Rs {total:,.2f}")
    return total


if __name__ == "__main__":
    staff = [
        FullTimeEmployee("E101", "Asha", "CSE", 30000, 6000, 2500, 1000),
        PartTimeEmployee("E102", "Ravi", "Library", 350, 24),
        Intern("E103", "Meera", "IT Support", 8000, 0.9),
    ]
    payroll_report(staff)

