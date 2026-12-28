import threading
#Proved : Single Threaded Application
def Demo() :
    print("Inside Demo: ",threading.get_ident())


def main():
    print("Inside main: ",threading.get_ident()) #Unique Identity of that Thread
    Demo()

if __name__ == "__main__" :
    main()