num = int(input("Value: "))
count = 0

while num != 1:
    if num % 2 == 0:
        print(f"{num:.0f}")
        num /= 2
    elif num % 2 == 1:
        print(f"{num:.0f}")
        num = (num * 3) + 1
    count += 1
print(f"{num:.0f}\nThe program has run {count} times.")
