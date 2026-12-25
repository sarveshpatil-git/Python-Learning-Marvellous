Max = lambda A,B : A>B
    
def main() :
    Num1 = int(input("Enter First number:"))
    Num2 = int(input("Enter Second number:"))

    result = Max(Num1,Num2)
    if result==True :
        print(f"Maximum number is {Num1}")
    else :
        print(f"Maximum number is {Num2}")


if __name__ == "__main__" :
    main()