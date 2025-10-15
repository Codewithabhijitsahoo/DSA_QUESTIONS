
l = [0, 1, 0, 2, 0, 4, 5]
j = 0
for i in range(len(l)):
    if l[i] != 0:
        l[j], l[i] = l[i], l[j]
        j += 1

print(l)
