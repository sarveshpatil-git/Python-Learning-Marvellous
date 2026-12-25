Min = lambda A,B : A>B
    
def main() :
    Num1 = int(input("Enter First number:"))
    Num2 = int(input("Enter Second number:"))

    result = Min(Num1,Num2)

    if result==True :
        print(f"Minimum number is {Num2}")
    else :
        print(f"Minimum number is {Num1}")


if __name__ == "__main__" :
    main()

    