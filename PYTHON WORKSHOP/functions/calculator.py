def userInput():
    first_input=int(input("Enter the first number: "))
    second_input=int(input("Enter the second number: "))
    return first_input,second_input

def add(a=0,b=0):
    return a+b

def subtract(a=0,b=0):
    return a-b

def multiply(a=0,b=0):
    return a*b

def divide(a=0,b=0):
    return a/b

print("Welcome to the Calculator")
while True:
    print("select the choose:\n 1:add\n 2:subtract\n 3:multiply\n 4:divide\n 5:stop")
    choose = int(input("Enter your choice: "))
    if(choosee==1):
        x,y=userInput()
        print(f"Addition of two Numbers :{add(x,y)}")

        elif(choice==2):
            x,y=userInput()
            print(f"Subtraction of two Numbers :{subtract(x,y)}")

        elif(choice==3):
            x,y = userInput()
            print(f"Multiplication of two Numbers :{multiply(x, y)}")

        elif(choice==4):
            x,y=userInput()
            print(f"Division of two Numbers :{divide(x,y)}")

        elif(choice==5):
            x,y=userInput()
            print(f"thankyou for choosing me")







