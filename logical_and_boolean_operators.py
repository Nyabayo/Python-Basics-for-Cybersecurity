#LOGICAL OPERTORS AND BOOLEAN VALUES
#DEFINTITION
#Logical operators are used to combine conditional statements.
#logical operation, operator and example
#Example
# # age = 10
# if age >=18:
#     print("You are eligible to vote.")
# else:
#     print("You are still children.")

#Boolean operators
#and
#or
#not
#Example

# a =134
# if a == 1 or a < 2:
#     print("True")   

#example
# name = "bob" 
# hungry = True
# if name == "bob" and hungry == True:
#     print("bob is hungry")
# elif name == "bob" and not hungry:
#     print("Bob is not hungry")
# else: # If all other if conditions are not met
#     print("Not sure who this is or if they are hungry") 

age = input("Enter your age: ")
age = int(age)
if age >= 18 and age <= 65:
    print("You are eligible to work.")
else:
    print("You are not eligible to work.")