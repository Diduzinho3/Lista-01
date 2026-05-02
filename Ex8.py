num1 = int(input("Value 1: "))
num2 = int(input("Value 2: "))

if num1 < num2:
    num1, num2 = num2, num1
while num2 != 0:
    quo = num1 % num2
    num1 = num2
    num2 = quo
print(num1)
