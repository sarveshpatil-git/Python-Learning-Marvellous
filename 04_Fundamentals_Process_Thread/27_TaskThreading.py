import threading

def print_numbers(Num) :
    for i in range(1,Num):
        print(i)

def print_alphabets(Num) :
    for i in range(65,Num) :
        print(chr(i),end=" ")

def main() :
    print("Main Thread Started ")
    t1 = threading.Thread(target=print_numbers,args=(6,))
    t2 = threading.Thread(target=print_alphabets,args=(91,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main Thread Ended ")

if __name__ == "__main__" :
    main()