import MarvellousList as m

def main() :
    data=[]

    size=int(input("Enter number of elements : "))

    print("Pls Enter the elements :")

    for i in range(size) :
        No=int(input())
        data.append(No)

    Result= m.summation(data)
    print("The summation is :",Result)
   

if __name__ == "__main__" :
    main()
