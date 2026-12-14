number = 1
total1 = 0
total2 = 0
while number != 0:
    number = int(input('enter a number'))
    total1 = total1+1
    total2 = total2+number
print('amount of number entered: ',total1)
print('sum of all numbers =',total2)
mean = total2/total1
print('the mean is', mean)