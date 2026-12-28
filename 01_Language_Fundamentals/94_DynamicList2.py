def summation(values):
    print("Values from summation function: ",values)


def main() :
    data=[]

    size=int(input("Enter number of elements : "))

    print("Pls Enter the elements :")

    for i in range(size) :
        No=int(input())
        data.append(No)
    summation(data)

if __name__ == "__main__" :
    main()
