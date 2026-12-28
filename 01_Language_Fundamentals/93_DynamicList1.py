def main() :
    data=[]

    size=int(input("Enter number of elements : "))

    print("Pls Enter the elements :")

    for i in range(size) :
        No=int(input())
        data.append(No)

    print("User entered data :",data)

if __name__ == "__main__" :
    main()
