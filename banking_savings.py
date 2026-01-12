#Building a savings tracking system
#Features
'''
Features:
-Set new savings goals based on user target
-savings goal
-savings progress
-savings goal status
-savings goal notification

Requirements:
user_ID
target_amount
target_date
savings_goal
amoubnt_saved

Pseudocode draft:
create a user account
user = {id,name,target_amount,due_date}
collect the data from user and store in user object
collect current savings from user
checke against target and alert on remaining amount to target
check due date against last date of update savings and notify user if due date is near

Actual pseudocode:
Savings tracking bank system

start Savings tracking bank system
create savings goal
get (user_ID, target_amount, target_date)
set amount saved to 0
set goal_status to active 
store (user_ID, target_amount, target_date, amount_saved, goal_status) 
return "savings successfully created"
UpdateSavingsProgress
user_id input
additional_amount input

retrieve user_savings record for the user-id
update savings record with the new amount_saved

If amount_saved>=target amount then 
goal_status="completed"
update goal_status
return congrats msg
else
return "progress, total current savings"

Check GoalStatus 
user_id input
retrieve user_savings record for the user-id
if goal_status=="completed" then
return congrats, goal completed
else
remain = target_amount - amount_saved
return "goal still active, remaining amount to target is remain"

SendDeadlineNotification
user_id input
retrieve user_savings record for the user-id
get current date
days remaining = target_date - current_date
if days_remaining <=5 and remaining_amount>0 Then
message,saving deadline is near, remaining amout, days left
else
return no new notice

Main Program
display welcome to the savings goal tracking system
while loop
display choose an option
1. Create Savings Goal
2. Update Savings Progress
3. Check Goal Status
4. Send Deadline Notification
5. Exit

choice input

if choice==1 then:
map choices to write functions

else if choice then
map choices to write functions



'''

# from datetime import datetime, timedelta

# savings_goals = {}

# def create_savings_goal():
#     user_id = input("Enter your user ID: ")
#     target_amount = float(input("Enter your target savings amount: "))
#     target_date_str = input("Enter your target date (YYYY-MM-DD): ")
#     target_date = datetime.strptime(target_date_str, "%Y-%m-%d").date() #readable state
    
#     savings_goals[user_id] = {
#         "target_amount": target_amount,
#         "target_date": target_date,
#         "amount_saved": 0.0,
#         "goal_status": "active"
#     }
    
#     print("Savings goal successfully created!")
    
#     def update_savings_progress():
#      user_id = input("Enter your user ID: ")
#     if user_id not in savings_goals:
#         print("No savings goal found for this user ID.")
#         return
#     additional_amount = float(input("Enter the amount to add to your savings: "))
#     goal = savings_goals[user_id]
    
#     goal["amount_saved"] += additional_amount
#     if goal["amount_saved"] >= goal["target_amount"]:
#         goal    ["goal_status"] = "completed"
#         print("Congratulations ! You've reached your savings goal!")
#     else:
#         print(f"Your current savings amount is: {goal['amount_saved']}")
        
# def check_goal_status():
#     user_id = input("Enter your user ID: ")
    
#     if user_id not in savings_goals:
#         print("No savings goal found for this user ID.")
#         return
#     goal = savings_goals[user_id]
    
#     if goal["goal_status"] == "completed":
#         print("Congratulations! Your savings goal is completed.") 
#     else:
#         remaining_amount = goal["target_amount"] - goal["amount_saved"]
#         print(f"Your savings goal is still active. Remaining amount to target is: {remaining_amount}")
        
# def send_deadline_notification():
#     user_id = input("Enter your user ID: ")
    
#     if user_id not in savings_goals:
#         print("No savings goal found for this user ID.")
#         return
#     goal = savings_goals[user_id]
#     current_date = datetime.now().date()
#     days_remaining = (goal["target_date"] - current_date).days
    
#     if days_remaining <= 5 and goal["amount_saved"] < goal["target_amount"]:
#         remaining_amount = goal["target_amount"] - goal["amount_saved"]
#         print(f"Reminder: Your savings deadline is near! You have {days_remaining} days left to save {remaining_amount}.")
#     else:
#         print("No new notifications.")
# def main():
#     print("Welcome to the Savings Goal Tracking System!")
    
#     while True:
#         print("\nChoose an option:")
#         print("1. Create Savings Goal")
#         print("2. Update Savings Progress")
#         print("3. Check Goal Status")
#         print("4. Send Deadline Notification")
#         print("5. Exit")
        
#         choice = input("Enter your choice (1-5): ")
        
#         if choice == '1':
#             create_savings_goal()
#         elif choice == '2':
#             update_savings_progress()
#         elif choice == '3':
#             check_goal_status()
#         elif choice == '4':
#             send_deadline_notification()
#         elif choice == '5':
#             print("Thanks for using the Savings Goal Tracking System. Goodbye!")
#             break
#         else:
#             print("Invalid choice! Please try again.")
            
# main()            

from datetime import datetime, timedelta

savings_goals = {}

def create_savings_goal():
    user_id = input("Enter your user ID: ")
    target_amount = float(input("Enter your target savings amount: "))
    target_date_str = input("Enter your target date (YYYY-MM-DD): ")
    target_date = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    
    savings_goals[user_id] = {
        "target_amount": target_amount,
        "target_date": target_date,
        "amount_saved": 0.0,
        "goal_status": "active"
    }
    
    print("Savings goal successfully created!")


def update_savings_progress():
    user_id = input("Enter your user ID: ")
    
    if user_id not in savings_goals:
        print("No savings goal found for this user ID.")
        return

    additional_amount = float(input("Enter the amount to add to your savings: "))
    goal = savings_goals[user_id]
    
    goal["amount_saved"] += additional_amount
    
    if goal["amount_saved"] >= goal["target_amount"]:
        goal["goal_status"] = "completed"
        print("🎉 Congratulations! You've reached your savings goal!")
    else:
        print(f"Your current savings amount is: {goal['amount_saved']}")


def check_goal_status():
    user_id = input("Enter your user ID: ")
    
    if user_id not in savings_goals:
        print("No savings goal found for this user ID.")
        return
        
    goal = savings_goals[user_id]
    
    if goal["goal_status"] == "completed":
        print("🎉 Congratulations! Your savings goal is completed.")
    else:
        remaining_amount = goal["target_amount"] - goal["amount_saved"]
        print(f"Your savings goal is still active. Remaining amount to target is: {remaining_amount}")


def send_deadline_notification():
    user_id = input("Enter your user ID: ")
    
    if user_id not in savings_goals:
        print("No savings goal found for this user ID.")
        return
        
    goal = savings_goals[user_id]
    current_date = datetime.now().date()
    days_remaining = (goal["target_date"] - current_date).days
    
    if days_remaining <= 5 and goal["amount_saved"] < goal["target_amount"]:
        remaining_amount = goal["target_amount"] - goal["amount_saved"]
        print(f"⚠️ Reminder: Your savings deadline is near! "
              f"You have {days_remaining} days left to save {remaining_amount}.")
    else:
        print("No new notifications.")


def main():
    print("Welcome to the Savings Goal Tracking System!")
    
    while True:
        print("\nChoose an option:")
        print("1. Create Savings Goal")
        print("2. Update Savings Progress")
        print("3. Check Goal Status")
        print("4. Send Deadline Notification")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            create_savings_goal()
        elif choice == '2':
            update_savings_progress()
        elif choice == '3':
            check_goal_status()
        elif choice == '4':
            send_deadline_notification()
        elif choice == '5':
            print("Thanks for using the Savings Goal Tracking System. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


# Run the program
main()
