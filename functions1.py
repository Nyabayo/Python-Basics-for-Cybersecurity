# def sayhello(name):
#     print("Hello " + name + "!v Nice to meet you.")
# sayhello("Alice")    

def calcCost(item):
    if(item == "sweets"):
        return 3.99
    elif(item == "orange"):
        return 1.99
    else:
        return 0.99
spent = 10
spemt = spent + calcCost("sweets")    
print("You have spent:" + str(spent))
