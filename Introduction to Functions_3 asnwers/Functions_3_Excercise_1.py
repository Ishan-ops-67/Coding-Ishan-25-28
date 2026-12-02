def some_function(string1):
    for i in string1:
        if i.isupper():
            print(i)

string1 = input("enter a string: ")
some_function(string1)
