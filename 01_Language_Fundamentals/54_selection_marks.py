Marks=int(input("Enter the marks of Student:"))

if (Marks>=90 and Marks<=100) :
    print("A")
elif (Marks>=80 and Marks<=89) :
    print("B")
elif (Marks>=70 and Marks<=79) :
    print("C")
elif (Marks>=60 and Marks<=69) :
    print("D")
elif (Marks<0 or Marks>100):
    print("Invalid Marks")
else :
    print("Fail")



