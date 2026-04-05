arr=[-2,6,1,-4,2]
max_ending=arr[0]
min_ending=arr[0]
ans=arr[0]

for right in range(1,len(arr)):

    n1=arr[right]
    n2=min_ending*arr[right]
    n3=max_ending*arr[right]

    min_ending=min(n1,n2,n3)

    max_ending=max(n1,n2,n3)

    ans=max(ans,max_ending)

print(ans)


