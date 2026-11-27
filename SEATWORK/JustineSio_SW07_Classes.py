class Employee:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department

employee1 = Employee("E001", "Ana Cruz", "IT")

print(employee1.employee_id)
print(employee1.name)
print(employee1.department)
