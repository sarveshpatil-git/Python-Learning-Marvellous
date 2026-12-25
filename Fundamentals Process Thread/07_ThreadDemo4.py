import threading

#Proved : Single Threaded Application
def Demo() :
    print("Inside Demo: ",threading.get_ident())

def Hello() :
    print("Inside Hello: ",threading.get_ident())    

#Multi Threading
def main(): #Parent
    print("Inside main: ",threading.get_ident()) #Unique Identity of that Thread

    t1 = threading.Thread(target=Demo) #Telling Thread to call Demo #Child #Call back function
    t2 = threading.Thread(target=Hello) #Telling Thread to call Hello #Child

    t1.start() #Thread Chalu
    t2.start() #Thread Chalu

if __name__ == "__main__" :
    main()