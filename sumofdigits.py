n = int(input("enter a num"))
R=0
while n>0:
    R+=n%10
    n = n // 10
print("sum of digits is", R)
