try:
    salary = int(input("Enter your salary: "))  # Try to convert input to an integer
except ValueError:
    print("Invalid input. Please enter a numeric value for salary.")
    exit()  # Exit the program if the input is invalid

tax = salary * 0.15
net_pay = salary - tax
print("Net pay: " + net_pay)
