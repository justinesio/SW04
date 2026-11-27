employees = {
    "E001": "Ana Cruz",
    "E002": "Ben Santos",
    "E003": "Carla Reyes"
}

print("EMPLOYEE DIRECTORY")
print(employees)

print()
print("Employee E001:", employees["E001"])

employees["E004"] = "Dino Lim"

print("\nAFTER ADDING EMPLOYEE")
print(employees)

employees["E002"] = "Benjamin Santos"

print("\nAFTER UPDATING EMPLOYEE")
print(employees)


print("\nSEARCH EMPLOYEE")

search_id = input("Enter employee ID: ")

if search_id in employees:
    print("Employee found:", employees[search_id])
else:
    print("Employee not found.")


print("\nALL EMPLOYEES")

for employee_id, employee_name in employees.items():
    print(employee_id, "-", employee_name)


delete_id = input("Enter employee ID to delete: ")

if delete_id in employees:
    del employees[delete_id]
    print("Employee deleted.")
else:
    print("Employee not found.")

print("\nAFTER DELETING EMPLOYEE")

for employee_id, employee_name in employees.items():
    print(employee_id, "-", employee_name)


print("\nFINAL EMPLOYEE DIRECTORY")

for employee_id, employee_name in employees.items():
    print(employee_id, "-", employee_name)

print("Total Employees:", len(employees))
