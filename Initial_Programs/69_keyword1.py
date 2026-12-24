def Display(Name,Marks,Age) :
    print("Students name :",Name)
    print("Students marks :",Marks)
    print("Students age:",Age)

def main() :
    Display(Age=34,Name="Rahul",Marks=78.90)
    #Display(Name="Pooja",Age=36) ->Not allowed

if __name__ == "__main__" :
    main()