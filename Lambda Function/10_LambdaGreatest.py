Function = lambda a,b,c: a if a>b and a>c else (b if b>a and b>c else c)

def main():
    num1 = int(input("Enter first Number: "))
    num2 = int(input("Enter second Number: "))
    num3 = int(input("Enter third Number: "))

    print("Greatest Number is:", Function(num1,num2,num3))

if __name__ == "__main__":
    main()