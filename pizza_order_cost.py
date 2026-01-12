#PLANNING AND REQUIREMENTS DRAFT
'''/
Step 1: Defining the Problem

To create a program that calculates the cost of a pizza order, the user will input:

Pizza size (small or large)

Number of toppings

Delivery distance in miles

The program will calculate:

Base cost based on pizza size

Cost of toppings

Delivery fee based on distance

The total cost will be displayed at the end.
'''
#Designing 
#PSEUDOCODE DRAFT
'''
Step2 : Designing Pseudocode

START
    PROMPT user for pizza size (small or large)
    IF pizza size is small THEN
        SET base_cost = $8
    ELSE IF pizza size is large THEN
        SET base_cost = $12

    PROMPT user for number of toppings
    SET topping_cost = toppings * $1

    PROMPT user for delivery distance
    IF distance <= 5 THEN
        SET delivery_fee = $2
    ELSE
        SET delivery_fee = $2 + (distance - 5) * $1

    CALCULATE total_cost = base_cost + topping_cost + delivery_fee

    DISPLAY total_cost using f-string
END

'''
#IMPLEMENTING
# Step 3: Implementing the Code
# Also prober commenting the code for clarity 
# pizza_order_cost.py

# Function for calculating the total pizza order cost
def calculate_total_cost():
    # Step 1: asking for user inputs
    pizza_size = input("Enter pizza size (small or large): ").lower()
    toppings = int(input("Enter the number of toppings: "))
    distance = float(input("Enter delivery distance in miles: "))

    # Step 2: Calculating base cost based on pizza size
    if pizza_size == "small":
        base_cost = 8
    elif pizza_size == "large":
        base_cost = 12
    else:
        print("Invalid pizza size!")
        return

    # Step 3: Calculating topping cost
    topping_cost = toppings * 1

    # Step 4: Calculating delivery fee
    if distance <= 5:
        delivery_fee = 2  # $2 for the first 5 miles
    else:
        delivery_fee = 2 + (distance - 5)  # $1 for each additional mile

    # Step 5: Calculating total cost
    total_cost = base_cost + topping_cost + delivery_fee

    # Step 6: Displaying the total cost
    print(f"The total cost of your pizza order is: ${total_cost:.2f}")

# Step 7: Calling the function to run the program
calculate_total_cost()

