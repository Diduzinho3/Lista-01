num = str(input("Value: "))
sum = 0

for i in range(len(num)):
    sum += int(num[i])

if int(num) % sum == 0:
    print("Harshad number.")
else:
    print("It's not a Harshad number.")
