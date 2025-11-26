age=int(input("enter your age : "))
def vote(age):
    if (age>18):
        print("you are eligible to vote")
    elif(age<18):
        print("you are not eligible to vote")
vote(age)