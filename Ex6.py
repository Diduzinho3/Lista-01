num = int(input("Value: "))

if num > 0:
    for i in range(num-1, 0, -1):
        num *= i
    print(f"Result: {num}")
elif num == 0:
    print("Result: 1")
else:
    print("Write down any positive integer number.")
