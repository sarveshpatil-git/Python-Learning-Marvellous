Square = lambda n : n*n

def main() :
    Num = int(input("Enter a number:"))

    Result = Square(Num)

    print(f"The square of number {Num} is: {Result}")


if __name__ == "__main__" :
    main()