from functools import reduce

ChkOdd = lambda N : N%2!=0

Increment = lambda N : N*1

Product = lambda A,B : A*B


def main() :
    Data = []

    Size = int(input("Enter Number of Elements to Enter : "))

    for i in range(Size) :
        No=int(input("Enter Number : "))
        Data.append(No)

    print(Data) 

    fData = list(filter(ChkOdd,Data))   
    print("Filtered Data : ",fData)

    mData = list(map(Increment,fData))
    print("Mapped Data : ",mData)

    rData = reduce(Product,mData)
    print("Reduced Data : ",rData)
    

if __name__ == "__main__" :
    main()