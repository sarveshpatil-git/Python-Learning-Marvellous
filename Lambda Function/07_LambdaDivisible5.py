Divisible = lambda n : (n%5)==0

def main() :
    Num = int(input("Enter a number :"))

    Result = Divisible(Num)
    
    if Result==True :
        print("True")
    else :
        print(False)


if __name__ == "__main__" :
    main()