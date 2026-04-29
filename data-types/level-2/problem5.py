employees = {
    101: {"name": "Vaidik", "salary": 60000},
    102: {"name": "Ravi", "salary": 50000},
    103: {"name": "Shivam", "salary": 70000}
}

emp_id = int(input("Enter employee ID: "))

print(employees.get(emp_id, "Employee not found"))