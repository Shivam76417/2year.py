N = int(input("Enter a positive integer: "))

total = 0
for i in range(1, N + 1):
    total += i
print("The sum of the first", N, "natural numbers is:", total)