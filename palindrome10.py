A = int(input("Enter an no"))
reverse_num = 0
temp = A

while temp > 0:
    reverse_num = reverse_num * 10 + temp % 10
    temp //= 10

if A == reverse_num:
    print("Yes")
else:
    print("No")