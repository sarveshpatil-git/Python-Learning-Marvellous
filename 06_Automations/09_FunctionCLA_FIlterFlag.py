import sys

def main() :
    if ( len(sys.argv)==1) :
        print("Unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting usage of automation script")
        return

    if ( len(sys.argv) != 3 ) :
        print("Invalid no of arguments")
        return 
    
    No1 = int(sys.argv[1])

    No2 = int(sys.argv[2])

    Ans = No1/No2
    print("Division is :",Ans)

if __name__ == "__main__" :
    main()