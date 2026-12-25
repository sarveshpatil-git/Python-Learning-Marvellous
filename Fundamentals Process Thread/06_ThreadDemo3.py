import threading
#Proved : Single Threaded Application
def Demo() :
    print("Inside Demo: ",threading.get_ident())

#Multi Threading
def main(): #Parent
    print("Inside main: ",threading.get_ident()) #Unique Identity of that Thread
    t1 = threading.Thread(target=Demo) #Telling Thread to call Demo #Child
    t1.start()

if __name__ == "__main__" :
    main()