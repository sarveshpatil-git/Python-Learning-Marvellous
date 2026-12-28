from functools import reduce

def CheckDivisible(no) :
    return (no%5)==0

def Increment(no) :
    return no+1

def Addition(A,B) :
    return A+B

def main() :
    Data = []

    Size = int(input("Enter Elements to Enter :"))

    for i in range(Size) :
        no=int(input("Enter Elements :"))
        Data.append(no)

    print("Inserted Data :",Data)


    FData = list(filter(CheckDivisible,Data))
    print("Filtered Data:",FData)

    MData = list(map(Increment,FData))
    print("Mapped Data:",MData)

    RData = reduce(Addition,MData)
    print("Reduced Data:",RData)

if __name__ == "__main__" :
    main() 