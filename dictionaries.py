#dictionaries are mutable data types in Python that store key-value pairs.
#mutable,ordered,key-value pairs


def create_person():
    person = {}
    bio = []

    person['name'] =input("Enter your name: ")
    person['age'] = int(input("Enter your age: "))
    person['height'] = float(input("Enter your height: "))
    person['sex'] =input("Enter your gender: ")
    person['is alive'] = bool(input("Are you alive? (True/False): "))

    print
    
