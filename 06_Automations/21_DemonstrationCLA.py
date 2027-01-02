import sys 
print("----Marvellous Infosystem----")
print("Demonstration of Command Line Arguments")
print("Application Name : "+sys.argv[0])

x = int(sys.argv[1])
y = int(sys.argv[2])

z = x + y
print(z)