def summation(values) :
    sum=0
    for x in values:
        sum=sum+x
    return sum

def main() :
    data=[]

    size=int(input("Enter number of elements : "))

    print("Pls Enter the elements :")

    for i in range(size) :
        No=int(input())
        data.append(No)

    Result=summation(data)
    print("The summation is :",Result)
   

if __name__ == "__main__" :
    main()
