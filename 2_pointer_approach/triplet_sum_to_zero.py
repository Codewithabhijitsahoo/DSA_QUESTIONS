
l=[4,-1,-1,0,1,2]
l.sort
n=len(l)
res=set()


for i in range(n-2):
    left=i+1
    right=n-1
    while left<right:
        sum=l[i]+l[left]+l[right]
        if sum==0:
            res.add((l[i],l[left],l[right]))
            left+=1
            right-=1  
            
        elif sum<0:
            left+=1
        else:
            right-=1
print(list(res))