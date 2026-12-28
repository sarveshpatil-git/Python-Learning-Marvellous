# SERIAL PROCESSING 

def Add(A,B) :
    Ans=A+B
    print("Addition is :",Ans)

def Sub(A,B) :
    Ans=A-B
    print("Subtraction is:",Ans)

def main():
    print("Main Thread Started")

    Add(11,10)
    Sub(11,10)

    print("Main Thread Started")

if __name__ == "__main__" :
    main()        