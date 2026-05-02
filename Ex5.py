char = str(input("Value: "))
sum = 0
digits = []

for i in range(0, len(char)):
    sum += int(char[i])
    digits.append(char[i])

print("+ ".join(digits), "=", sum)