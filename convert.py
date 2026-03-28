#user input
userInput = int(input("ENTER YOUR METERS HERE : "))

def convertToCentimeters(n):
    return f"{n*100} cm"


print(convertToCentimeters(userInput))