
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
    def display(self):
        print(f"ID: {self.emp_id}, Name: {self.name}, Salary: {self.salary}")
emp1 = Employee(6280, "Bharath", 50000)
emp2 = Employee(6381, "Mahesh", 60000)
emp3 = Employee(6282, "Shreyas", 55000)
employees = [emp1, emp2, emp3]
for emp in employees:
    emp.display()