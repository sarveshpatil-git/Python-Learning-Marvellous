def CheckEven(No) :
    return (No%2==0)

def Increment(No) :
    return No+1

def Addition(A,B) :
    return A+B

def filterx(Task,Elements) :
    Result=[]

    for no in Elements :
        Ret=Task(no)

        if Ret==True :
            Result.append(no)

    return Result 

def mapx(Task,Elements) :
    Result=[]

    for no in Elements :
        Ret=Task(no) 
        Result.append(Ret)  

    return Result

 # [3,5,7,9]
def reducex(Task,Elements) :
    Ret=0

    for no in Elements :
        Ret=Task(Ret,no)
    return Ret
        
    
def main() :
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data: ",Data)

    fData=list(filterx(CheckEven,Data))
    print("Data after Filter: ",fData) #2,4,6,8

    mData=list(mapx(Increment,fData))
    print("Data after Map: ",mData) #3,5,7,9

    rData=reducex(Addition,mData)
    print("Data after Reduce: ",rData)


if __name__ == "__main__" :
    main()