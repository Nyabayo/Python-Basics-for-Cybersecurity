'''
Tuples
what are tuples in python?
- Tuples are ordered, immutable collections of items, similar to lists. 
However, unlike lists, tuples are immutable, meaning their contents
cannot be changed after creation
- Tuples are defined by enclosing items in parentheses `()`, with items separated by commas.
- Tuples can contain items of different data types, including strings, integers, floats, and even other tuples. 
IN CYBER SECURITY:
-Data Integrity: Tuples can be used to store sensitive information that should not be altered, ensuring data integrity.
- Configuration Settings: Tuples can hold configuration settings that should remain constant throughout the execution of a program.
- Immutable Records: Tuples can represent fixed records, such as user credentials or system parameters, that should not be modified.
- Performance Optimization: Tuples can be more memory-efficient than lists, making them suitable for storing large amounts of read-only data.

  
  # Creating a tuple
colors = ('red', 'green', 'blue')
colors[0] = 'yellow'  # This will raise a TypeError: Immutable
print(colors[0])  # Output: red

bio = ("Ernest", 24, 5.5, "Male", True)      
'''
#Accessing Tuple Elements
fruits = ("Orange", "Mango", "Banana")
'''
print(fruits[1])  # Output: Mango
#Number of items in a tuple
print(len(fruits))  # Output: 3
#for loop to iterate through a tuple
for fruit in fruits:
    print(fruit)
    
# to unpack a tuple into variables
(fruit1, fruit2, fruit3) = fruits
fruit1= "eggplant"
print(fruit1)  # Output: Orange
for item in fruits:
    print(item)

    
'''
#Tubles in functions
def get_user_info(name, age, Height):
    return (name, age, Height)
print(get_user_info("Ernest", 36, 5.6))

        
