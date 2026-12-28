#Prime Number 

num=int(input("Enter a number :"))

if (num<=0) :
    print("The Number is NOT PRIME")
else :
    for i in range (2,num):
        if (num%i==0):
            print("The Number is NOT PRIME")    
            break
    else:
        print("The Number is PRIME")
