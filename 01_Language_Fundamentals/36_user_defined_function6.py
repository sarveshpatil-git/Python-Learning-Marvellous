def Addition(Num1,Num2):
    Result=0
    Result=Num1+Num2
    return Result

#Main calls Addition function & all necessary data stored in main()
def main():
    value1=int(input("Enter first number:"))
    value2=int(input("Enter second number:"))
    
    sum=Addition(value1,value2)
    
    print("Addition is:",sum)

#Starter calls main
if __name__ == "__main__":
    main()
