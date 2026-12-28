num1=int(input("Enter first Number:"))
num2=int(input("Enter second Number:"))
num3=int(input("Enter third Number:"))

if ( num1 > num2 and num1 > num3) :
    print("First Number",num1,"is greater then three numbers.")
elif (num2 > num1 and num2 > num3) :
    print("Second Number",num2,"is greater then three numbers.")
else :
    print("Third Number",num3,"is greater then three numbers.")
