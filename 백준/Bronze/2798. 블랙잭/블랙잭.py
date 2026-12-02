n,m = map(int, input().split())
cards = list(map(int, input().split()))

near = 0
for i in range(n):
    for j in range(i+1, n):
        for k in range(j+1, n):
            s = cards[i] + cards[j] + cards[k]

            if s <= m and abs(near-m) > abs(s-m):
                near = s
print(near)