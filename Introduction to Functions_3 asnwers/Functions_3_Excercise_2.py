def some_function(string1, option1):
    if option1 == 1:
        for i in string1:
            if i.isupper():
                print(i, end="")
    elif option1 == 2:
        for i in string1:
            if i.islower():
                print(i, end="")
    elif option1 == 3:
        print(string1)
    else:
        print("what u doing bradar")
string1 = input("enter a string: ")
option1 = int(input("enter 1, 2, or 3: "))
some_function(string1, option1)