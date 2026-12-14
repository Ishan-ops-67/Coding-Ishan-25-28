total = 0
number1 = int(input('enter a numebr'))
number2 = int(input('enter a numebr'))
for i in range(number1):
    if number1 >= number2:
        number1 = number1 - number2
        total= total + 1
print(total)
