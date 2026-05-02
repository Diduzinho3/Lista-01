num1 = int(input("First Value: "))
num2 = int(input("Second Value: "))
sum1 = 0
sum2 = 0

for i in range(1, num1):
    if num1 % i == 0:
        sum1 += i

for i in range(1, num2):
    if num2 % i == 0:
        sum2 += i

if sum1 == num2:
    print(f"The values {num1} and {num2} get the sum of divisors: {sum1} and {sum2}, which means that they're friends!")
else:
    print(f"The values {num1} and {num2} are not friends, because the sum of their divisors results in {sum1} and {sum2}.")