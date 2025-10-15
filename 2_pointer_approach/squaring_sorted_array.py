
num=[-4,-1,0,9,100]
n=len(num)
k=[0]*n
print(k)
i=0
j=n-1
pos=n-1
while i<=j:

    if abs(num[i])>abs(num[j]):
        k[pos]=num[i]**2
        i+=1
        pos-=1
    else:
        k[pos]=num[j]**2
        j-=1
        pos-=1
print(k)

