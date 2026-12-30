import threading
import time

def Sum(N) :
    Sum=0
    for i in range(N+1) :
        Sum=Sum+i
    print(Sum)

def Even(N) :
    for i in range(1,N+1):
        if N%i == 0 :
            print(i)

def Odd(N) :
    for i in range(1,N+1):
        if N%i != 0 :
            print(i)

def main() :
    Time_Started=time.perf_counter()
    print("Main Thread Started")

    t1 = threading.Thread(target=Sum,args=(100,))
    t2 = threading.Thread(target=Even,args=(5,))
    t3 = threading.Thread(target=Odd,args=(10,))

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()
    print("Main Thread Ended")
    Time_End=time.perf_counter()

    print(f"Total time : {Time_End-Time_Started :.4f} taken")


if __name__ == "__main__" :
    main()