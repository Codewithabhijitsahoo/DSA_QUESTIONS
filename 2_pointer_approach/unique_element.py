
l=[1,1,2,3,3,4,5]
n=len(l)
i=0
unique=[]
while i < n:
    if(l[i]!=l[i-1] or i==0) and (i==n-1 or l[i]!=l[i+1]):
        unique.append(l[i])
    i+=1
print(unique)