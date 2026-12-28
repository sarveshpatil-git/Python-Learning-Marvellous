def main() :
    data=[]

    size=int(input("Enter number of elements : "))

    print("Pls Enter the elements :")

    for i in range(size) :
        No=int(input())
        data.append(No)

    sum=0
    for x in data:
        sum=sum+x

    print("Summation is : ",sum)


if __name__ == "__main__" :
    main()
