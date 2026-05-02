num = 1
count = 0
list = []

while (count < 4):
    sum = 0
    for i in range(1, num):
        if num % i == 0:
            sum += i
            print(num, sum)
    
    if sum == num:
        list.append(sum)
        count += 1
    
    num += 1

print(*list)
