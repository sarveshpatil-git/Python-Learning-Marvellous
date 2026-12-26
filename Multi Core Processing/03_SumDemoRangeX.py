def SumCube(No) :
    Sum = 0
    for i in range(1,No+1,1) :
        Sum=Sum+(i**3)

    return Sum

print(SumCube(50000000))
