from functools import reduce

def CheckEven(No) :
    return (No%2==0)

def Increment(No) :
    return No+1

def Addition(A,B) :
    return A+B

def main() :
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    fData = list(filter(CheckEven,Data))

    print("Data after Filter:",fData)

    mData = list(map(Increment,fData))

    print("Data after Map:",mData)

    rData = reduce(Addition,mData)

    print("Data after reduce :",rData)

if __name__ == "__main__" :
    main()