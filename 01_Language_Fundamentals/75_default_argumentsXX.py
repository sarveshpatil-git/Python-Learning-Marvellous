def Area(PI=3.14 ,  Radius) :     #default arguments must always be at the end / Error
    Result = PI * Radius * Radius
    return Result

def main() :
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5,7.5)
    print(Ans)

    Ans = Area(PI=7.5,Radius=10.5)
    
if __name__ == "__main__" :
    main()