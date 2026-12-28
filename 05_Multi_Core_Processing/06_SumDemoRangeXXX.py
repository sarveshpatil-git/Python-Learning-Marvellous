import time
import os 

def SumCube(No) :
    Sum = 0
    print("PID is:",os.getpid())
    for i in range(1,No+1,1) :
        Sum=Sum+(i**3)

    return Sum

def main() :
    
    Start_Time = time.perf_counter()
    Data = [10000000,20000000,30000000,40000000]

    Result = []

    for no in Data :
        Ret = SumCube(no)
        Result.append(Ret)

    print(Result)
    End_Time = time.perf_counter()
    print(f"Time Required: {End_Time - Start_Time :.4f}")

if __name__ == "__main__" :
    main()
