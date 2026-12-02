from itertools import combinations

n, m = map(int, input().split())
seq = list(map(int, input().split()))
found = 0

for i in range(1, len(seq)+1):
    for c in combinations(seq, i):
        if sum(c) == m:
            found += 1

print(found)