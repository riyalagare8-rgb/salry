
try:
    salary = float(input("Enter the employee's salary (in ₹): "))
    if salary < 0:
        print("Salary cannot be negative.")
    else:
        print(f"Employee's Salary: ₹{salary:.2f}")
except ValueError:
    print("Invalid input. Please enter a numeric value.")
