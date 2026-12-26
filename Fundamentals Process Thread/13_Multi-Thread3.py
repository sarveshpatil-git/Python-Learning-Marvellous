# PARALLEL PROCESSING 
import threading

def Add(A,B) :
    Ans=A+B
    print("Addition is :",Ans)

def Sub(A,B) :
    Ans=A-B
    print("Subtraction is:",Ans)

def main():
    print("Main Thread Started")

    t1 = threading.Thread(target=Add,args=(11,10,))
    t2 = threading.Thread(target=Sub,args=(11,10,))

    t1.start()
    t2.start()

    print("Main Thread Terminated")

if __name__ == "__main__" :
    main()        