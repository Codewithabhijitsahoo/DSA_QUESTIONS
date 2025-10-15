
l = [5, 4, 3, 6, 8]
l.sort()
i = 0
j = len(l) - 1
target = 7

while i < j:
    s = l[i] + l[j]
    if s == target:
        print("found")
        break
    elif s < target:
        i += 1
    else:
        j -= 1
else:
    print("not found")
       