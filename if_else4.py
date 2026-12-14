Age=int(input("Enter your age:"))

#logical and or ...

if ((Age>=0) and (Age<=10)):
    print("Ticket Price : Free")
elif ((Age>=11) and (Age<=40)):
    print("Ticket Price : 1000")
elif ((Age>=41) and (Age<=65)):
    print("Ticket Price : 700")   
else:
    print("Ticket Price : 500")         