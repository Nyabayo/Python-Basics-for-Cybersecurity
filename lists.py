'''
LISTS
-Odered, mutable, allows duplicate elements
-Created using square brackets []

'''
#example of a list
numbers = [1, 2, 3, 4, 5]
print(numbers[0])  # Output: 1
#Modifying a list : Mutability
numbers[0] = 10
print(numbers)  # Output: [10, 2, 3, 4, 5]  
#Adding elements to a list
numbers.append(6)
print(numbers)  # Output: [10, 2, 3, 4, 5, 6]
#Removing elements from a list  
numbers.remove(3)
print(numbers)  # Output: [10, 2, 4, 5, 6]
#Iterating through a list   
for number in numbers:
    print(number)   
#List in functions
def get_even_numbers(num_list):
    return [num for num in num_list if num % 2 == 0]
print(get_even_numbers([1, 2, 3, 4, 5, 6]))  # Output: [2, 4, 6]

fruits = ['apple', 'banana', 'cherry' ]
#Heterogeneous List, 
bio = ['Ernest', 24, 5.5, 'Male', True]
bio.append('Kenyan')
print(bio)
for item in bio:
    print(item)
         




