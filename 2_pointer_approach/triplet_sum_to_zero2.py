
l=[4,-1,-1,0,1,2]
l.sort()
n=len(l)
res=[]


for i in range(n-2):
    if i > 0 and l[i] == l[i-1]:
        continue
    left = i + 1
    right = n - 1
    while left < right:
        s = l[i] + l[left] + l[right]
        if s == 0:
            res.append((l[i], l[left], l[right]))
            left += 1
            right -= 1
            while left < right and l[left] == l[left-1]:
                left += 1
            while left < right and l[right] == l[right+1]:
                right -= 1
        elif s < 0:
            left += 1
        else:
            right -= 1

print(res)