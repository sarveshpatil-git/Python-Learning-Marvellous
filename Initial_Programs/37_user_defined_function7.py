def Addition(Num1,Num2):
    Result=0
    Result=Num1+Num2
    return Result

def Substraction(Num1,Num2):
    Result=0
    Result=Num1-Num2
    return Result

def main():
    value1=int(input("Enter first number:"))
    value2=int(input("Enter second number:"))
    
    Ans=Addition(value1,value2)
    print("Addition is:",Ans)

    Ans=Substraction(value1,value2)
    print("Substraction is:",Ans)

if __name__ == "__main__":
    main()
