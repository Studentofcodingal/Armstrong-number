print("\n#=#=#=#=#Armstrong Number Checker Application#=#=#=#=#\n")
num = int(input("Enter a number : "))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10

if num == sum:
    print("Your number", num ,"is a Armstrong number")
else:
    print("Your number", num , "isn't a Armstrong number")