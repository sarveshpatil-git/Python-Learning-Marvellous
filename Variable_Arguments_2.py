def Display(*No) :
    print(No)
    print(type(No))
    print(len(No))

def main() :
    Display(11,90.89,"Pune",True) #Heterogenous 

if __name__ == "__main__" :
    main()
