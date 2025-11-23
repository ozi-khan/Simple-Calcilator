while True:
    num1= int(input("Enter the number:"))
    option=input("enter operator:")
    num2= int(input("Enter the number:"))


    if(option=="+"):
        print(f"{num1}+{num2} = {num1+num2}")
    elif(option=="-"):
        print(f"{num1}-{num2} = {num1-num2}")
    elif(option=="*"):
        print(f"{num1}*{num2} = {num1*num2}")
    elif(option=="/"):
        print(f"{num1}/{num2} = {num1/num2}")


    else:
        print("something went wrong!!!")
