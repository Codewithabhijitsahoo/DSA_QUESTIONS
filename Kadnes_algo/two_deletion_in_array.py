arr=[1,-2,-2,3]
onedeletion=arr[0]
twodeletion=arr[0]
ans=arr[0]
no_deletion=arr[0]


for right in range(1,len(arr)):
    twodeletion=max(onedeletion,twodeletion+arr[right])
    
    onedeletion=max(onedeletion+arr[right],no_deletion)
    
    n1=no_deletion+arr[right]
    n2=arr[right]
    
    no_deletion=max(n1,n2)
    
    

    ans=max(ans,onedeletion,no_deletion,twodeletion)
    
print(ans)