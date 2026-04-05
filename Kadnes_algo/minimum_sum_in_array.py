arr=[-2,-5,1,-4,3,2]
best_ending=arr[0]
ans=arr[0]

for right in range(1,len(arr)):

    n1=best_ending+arr[right]
    n2=arr[right]

    best_ending=min(n1,n2)
    ans=min(ans,best_ending)

print(ans)