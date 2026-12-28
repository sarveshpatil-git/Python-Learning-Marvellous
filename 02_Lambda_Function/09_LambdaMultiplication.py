Multiplication = lambda A,B : A*B
    
def main() :
    Num1 = int(input("Enter First number:"))
    Num2 = int(input("Enter Second number:"))

    Result = Multiplication(Num1,Num2)
    print(f"Product of {Num1} * {Num2} : {Result}")

if __name__ == "__main__" :
    main()