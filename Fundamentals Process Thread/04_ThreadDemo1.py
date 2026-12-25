import threading

def main():
    print("Inside main: ",threading.get_ident()) #Unique Identity of that Thread

if __name__ == "__main__" :
    main()