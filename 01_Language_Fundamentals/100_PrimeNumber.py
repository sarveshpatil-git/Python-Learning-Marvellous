def Prime(n) :
    flag = False

    if n==1 or n==0 :
        print("Number is Not a Prime Number")
    elif n>1 :
        for i in range(2,n) :
            if (n%i)==0 :
                flag = True

    if flag :
        print("Not Prime")
    else :
        print("Prime")    


def main() :
    Num = int(input("Enter a Number :"))

    Prime(Num)
    
if __name__ == "__main__" :
    main()
