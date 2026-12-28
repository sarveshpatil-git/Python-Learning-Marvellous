def Palindrome(n) :
    temp = n
    rev = 0
    while n>0 :
        digit=n%10
        rev=rev*10+digit
        n=n//10
    print(rev)

    if rev==temp :
        print("Palindrome")
    else :
        print("Not Palindrome")

def main() :
    num = int(input("Enter a Number :"))
    Palindrome(num)

if __name__ == "__main__" :
    main()