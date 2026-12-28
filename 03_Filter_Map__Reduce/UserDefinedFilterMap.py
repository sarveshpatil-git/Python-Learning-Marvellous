def CheckEven(No) :
    return (No%2==0)

def Increment(No) :
    return No+1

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
    
def main() :
    Data = [1,2,3,4,5,6]

    print("Input Data: ",Data)

    fData=list(filterx(CheckEven,Data))
    print("Data after Filter: ",fData)

    mData=list(mapx(Increment,fData))
    print("Data after Map: ",mData)



if __name__ == "__main__" :
    main()