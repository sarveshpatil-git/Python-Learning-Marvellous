import time
import multiprocessing

def SumEven(no) :
    sum=0
    print("SumEven Thread Started")
    for i in range(2,no,2) : #Direct Even
        sum=sum+i
    print("Sum of Even Elements:",sum)

def SumOdd(no) :
    sum=0
    print("SumOdd Thread Started")
    for i in range(1,no,2) : #Direct Odd
        sum=sum+i
    print("Sum of Odd Elements:",sum)


def main(): #Parent

    print("Main Thread Started")

    Start_Time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    End_Time = time.perf_counter()

    print(f"Time required :{End_Time-Start_Time :.4f}") #:.4f fixed size decimal

    print("Main Thread Terminated")


if __name__ == "__main__" :
    main()
