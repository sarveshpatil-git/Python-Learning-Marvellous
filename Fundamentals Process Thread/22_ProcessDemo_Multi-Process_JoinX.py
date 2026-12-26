# 22_ProcessDemo_Multi-Process_JoinX
import os
import multiprocessing

def SumEven() :
    
    print("SumEven Process Started with PID:",os.getpid())
    print("PID of Parent of SumEven is :",os.getppid())
    

def SumOdd() :

    print("SumOdd Process Started with PID:",os.getpid())
    print("PID of Parent of SumOdd is :",os.getppid())
    

def main(): #Parent

    print("Main Process Started with PID :",os.getpid())
    print("PID of Parent Process of Main Process :",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    

    print("Main Process Terminated")


if __name__ == "__main__" :
    main()
