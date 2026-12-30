import multiprocessing
import time

def Sum(N) :
    Sum=0
    for i in range(N+1) :
        Sum=Sum**i
    print(Sum)

def Even(N) :
    print("Even numbers are:")
    for i in range(1,N+1):
        if N%i == 0 :
            print(i)

def Odd(N) :
    print("Odd numbers are:")
    for i in range(1,N+1):
        if N%i != 0 :
            print(i)

def main() :
    Time_Started=time.perf_counter()
    print("Main Thread Started")

    t1 = multiprocessing.Process(target=Sum,args=(900000000,))
    t2 = multiprocessing.Process(target=Even,args=(5,))
    t3 = multiprocessing.Process(target=Odd,args=(10,))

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