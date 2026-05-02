num = str(input("Value: "))
sum = 0

for i in range(len(num)):
    sum += int(num[i])

if sum < int(num):
    print("Deficient number.")
elif sum == int(num):
    print("Perfect number.")
elif sum > int(num):
    print("Abundant number.")
