N = int(input("Enter an no "))

total = 0
num = abs(N)

while num > 0:
    total += num % 10
    num //= 10

print(total)