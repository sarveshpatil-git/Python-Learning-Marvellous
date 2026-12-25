Qube = lambda n : n*n*n

def main() :
    Num = int(input("Enter a number:"))

    Result = Qube(Num)

    print(f"The Qube of number {Num} is: {Result}")


if __name__ == "__main__" :
    main()