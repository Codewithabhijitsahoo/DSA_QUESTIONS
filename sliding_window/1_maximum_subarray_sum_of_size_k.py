k=3
arr=[2,1,5,1,3,2]

sum=arr[0]+arr[1]+arr[2]

l=0
max_sum=0
for i in range(3,len(arr)):
    sum_=sum-arr[l]+arr[i]
    sum_=sum

    max_sum=max(max_sum,sum_)


    l+=1



print(max_sum)

    