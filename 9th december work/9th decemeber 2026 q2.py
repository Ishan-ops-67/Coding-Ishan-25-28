number = 1
total = 0
code1 = 0.50
code2 = 1
code3 = 4
code4 = 7
code5 = 8
while number != 0:
    number = int(input('enter a number'))
    if number == 1:
        total = total + code1
    elif number == 2:
        total = total + code2
    elif number == 3:
        total = total + code3
    elif number == 4:
        total = total + code4
    elif number == 5:
        total = total + code5
    elif number == 6:
        total = total + code6
print('total price is',total)