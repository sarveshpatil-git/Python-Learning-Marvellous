import threading
def demo():
    print("Inside Demo",threading.get_ident())
def main() :
    print("Inside Main",threading.get_ident())
    demo()

if __name__ == "__main__" :
    main()