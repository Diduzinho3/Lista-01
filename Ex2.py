num = int(input("Value: "))
count = 3

while count > 0:
    num += 1
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{num} is prime")
        count -= 1