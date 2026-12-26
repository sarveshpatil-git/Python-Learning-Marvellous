import time

def SumEven(no) :
    sum=0
    for i in range(2,no,2) : #Direct Even
        sum=sum+i
    print("Sum of Even Elements:",sum)

def SumOdd(no) :
    sum=0
    for i in range(1,no,2) : #Direct Odd
        sum=sum+i
    print("Sum of Odd Elements:",sum)


def main(): #Parent
    Start_Time = time.perf_counter()
    SumEven(900000000)
    SumOdd(900000000)
    End_Time = time.perf_counter()
    print(f"Time required :{End_Time-Start_Time :.4f}") #:.4f fixed size decimal
    
if __name__ == "__main__" :
    main()
