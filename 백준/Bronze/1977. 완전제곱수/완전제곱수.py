import math
n, m = int(input()), int(input())
min_num = 0
total = 0
for i in range(n, m+1):
    root = math.isqrt(i)
    if root * root == i:
        total += i
        if min_num >= i or min_num==0:
            min_num = i

if total != 0:
    print(total)
    print(min_num)
else: 
    print(-1)