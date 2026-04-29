company = {
    "IT": ["Vaidik", "Ravi"],
    "HR": ["Shivam", "Raghav"],
    "Finance": ["Saurav", "Akshat"]
}

dept = input("Enter department: ")

if dept in company:
    print("Employees:", company[dept])
else:
    print("Department not found")