Addition = lambda A,B : A+B
    
def main() :
    Num1 = int(input("Enter First number:"))
    Num2 = int(input("Enter Second number:"))

    Result = Addition(Num1,Num2)
    print(f"Addition of {Num1} + {Num2} : {Result}")

if __name__ == "__main__" :
    main()