from functools import reduce

CheckEven= lambda No : No%2==0

Increment= lambda No : No+1

Addition= lambda A,B : A+B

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