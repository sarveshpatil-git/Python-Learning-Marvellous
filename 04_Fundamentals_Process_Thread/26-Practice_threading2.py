import threading
import time
def Display(Num) :
    print("Inside Display",threading.get_ident())
    for i in range(Num) :
        print(i)

def Sum(Num) :
    print("Inside Sum",threading.get_ident())
    Sum=0
    for i in range(2,Num,2):
        Sum=Sum+i
    print(Sum)

def main() :
    print("Inside main ",threading.get_ident())

    TimeS = time.perf_counter()

    T1 = threading.Thread(target=Display(11))

    T2 = threading.Thread(target=Sum(20))

    T1.start()
    T2.start()

    TimeE = time.perf_counter()
    print(f"{TimeE-TimeS :.4f}")
if __name__ == "__main__" :
    main()