Even = lambda n : (n%2)==0

def main() :
    Num = int(input("Enter a number :"))

    Result = Even(Num)
    
    if Result==True :
        print("True")
    else :
        print("False")


if __name__ == "__main__" :
    main()