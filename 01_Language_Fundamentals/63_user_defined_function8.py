def check_even_odd(A) :
    if A%2==0 :
        return "Even"
    else :
        return "Odd"

    
def main() :
    num=int(input("Enter a number to check Even OR Odd :"))
    Result=check_even_odd(num)
    print(Result)

if __name__ == "__main__" :
    main()
