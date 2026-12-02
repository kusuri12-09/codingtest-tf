dwarfs = [int(input()) for _ in range(9)]
sum_dwarfs = sum(dwarfs)

found = False
for i in range(len(dwarfs)):
    for j in range(i+1, len(dwarfs)):
        if sum_dwarfs-(dwarfs[i]+dwarfs[j]) == 100:
            dwarfs.pop(j)
            dwarfs.pop(i)
            found = True
            break
    if found:
        break

dwarfs.sort()
print(*dwarfs, sep='\n')
