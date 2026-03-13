# 2-sum problem


# l=[1,2,3,4,5]
# left=0
# right=len(l)-1
# target=7

# while left< right:
#     sum=l[left]+l[right]
#     if sum==target:
#         print("hit",l[left],l[right])
#         left+=1
#         right-=1
#     elif sum<target:
#         left+=1
#     else:
#         right-=1


# all zeros one side

# l=[0,1,0,2,0,3]

# count=0

# for i in range(len(l)):
#     if l[i]!=0:
#         l[i],l[count]=l[count],l[i]
#         count+=1

# print(l)  

#unique element

# l=[1,1,2,3,4,5,5]

# uniquie=0

# for i in range(1,len(l)):
#     if l[uniquie]!=l[i]:
#         uniquie+=1
#         l[uniquie]=l[i]

# print(l[:uniquie+1])


#only take unique element

# l=[1,1,2,3,4,5,5]
# n=len(l)

# unique=[]

# for i in range(len(l)):
#     if( l[i]!=l[i-1] or i==0) and(i==n-1 or l[i]!=l[i+1]):
#         unique.append(l[i])
        
# print(unique)

#3 sum problem

# l=[1,2,3,4,5,6,7]


# k=len(l)
# target=11

# for i  in range(k-2):
#     left=i+1
#     right=k-1

#     while left<right:

#         sum=l[i]+l[left]+l[right]
#         if sum==target:
#             print("hit",l[i],l[left],l[right])
#             left+=1
#             right-=1
#         elif sum<target:
#             left+=1
#         else:
#             right-=1

#most water in the container

# l=[1,2,3,4,5,6]


# max_area=0
# left=0
# right=len(l)-1
# while left<right:
#     width=right-left
#     height=min(l[left],l[right])
#     area=width*height

#     if area>max_area:
#         max_area=area
#     if left<right:
#         left+=1

#     else:
#         right-=1

# print(max_area)


# triplet sum is zero

# l=[-1,0,1,2,-1,-4]
# l.sort()

# for i in range(len(l)-2):
#     if l[i]==l[i-1] and i>0:
#         continue

#     left=i+1
#     right=len(l)-1

#     while left < right:
#         sum=l[i]+l[left]+l[right]
#         if sum==0:
#             print("hit",l[i],l[left],l[right])
#             left+=1
#             right-=1

#             while left<right and l[left]==l[left-1]:
#                 continue
#             while left<right and l[right]==l[right+1]:
#                 continue
#         elif sum<0:
#             left+=1
#         else:
#             right-=1


#triplet with closest sum

# l=[1,2,3,4,5,6]
# target=6
# count=0
# k=[]
# for i in range(len(l)-2):
#     left=i+1
#     right=len(l)-1

#     while left<right:
#         sum=l[i]+l[left]+l[right]

#         if sum==target:
#             count=right-left
#             k.append((l[i],l[left],l[right]))
#             left+=1
#             right-=1
#         elif sum<target:
#             left+=1
#         else:
#             right-=1
# print(count)
# print(k)

#subarrays with product less than target
# l=[10,5,2,6]
# target=100
# left=0
# product=0
# count=0
# for right in range(len(l)):
#     product=product*l[right]

#     while product>target and left<=right:
#         product=product//l[left]
#         left+=1
#     count=(right-left+1)

# print(count)


# 2 sum problem

# l=[1,2,3,4,5,6]
# left=0
# right=len(l)-1
# target=9

# while left < right:
#     sum=l[left]+l[right]

#     if sum==target:
#          print('hit ',l[left],l[right])
#          left+=1
#          right-=1
#     elif left <target:
#         left+=1
#     else:
#         right-=1    


# 3 sum problem


# j = [1, 2, 3, 4, 5, 6]
# target = 9

# for i in range(len(j) - 2):
#     left = i + 1
#     right = len(j) - 1
#     while left < right:
#         _sum = j[i] + j[left] + j[right]
#         if _sum == target:
#             print("hit", j[i], j[left], j[right])
#             left += 1
#             right -= 1
#         elif _sum < target:
#             left += 1
#         else:
#             right -= 1




# container with most water 


# p=[1,2,3,24,54,6]

# left=0
# right=len(p)-1
# max_area=0
# while left < right :
#     width=right-left
#     height=min(p[left],p[right])
#     area=width*height

#     if area>max_area:
#         max_area=area
  
#     if left<right:
#         left+=1

#     else:
#         right-=1

# print(max_area)


# all zeros one side

# l=[0,1,2,3,0,4]

# count=0

# for i in range (1,len(l)):
    
#     if l[i]!=0:
#         l[count],l[i]=l[i],l[count]
#         count+=1

# print(l)


# unique elements in the list

# l=[1,2,2,3,4,4]

# count=0
# for i in range (len(l)):
#     if l[count]!=l[i]:
#         count+=1
#         l[count]=l[i]

# print(l[:count+1])        

# find unique elements in the list

# l=[1,1,2,3,4,5,5]

# k=[] 
# n=len(l)
# for i in range (len(l)):

#     if (l[i]!=l[i-1] or i==0) and ( i==n-1 or l[i]!=l[i+1]) :
#        k.append(l[i])

# print(k)



# k=[2,3,4,5,6]
# left=0
# right=len(k)-1
# target=9
# while left<=right:
#     sum=k[left]+k[right]
#     if sum==target:
#         print('hit',k[left],k[right])
#         left+=1
#         right-=1
#     elif sum<target:
#         left+=1
#     else:
#         right-=1


# k=[2,3,4,5,6.7,8]
# target=9

# for i in range(len(k)-2):
    
#     while k[i]==k[i-1] and i>0 :
#         continue
    

#     left=i+1
#     right=len(k)-1
#     while left<right:
#         sum=k[i]+k[left]+k[right]

#         if sum==target:

#             print("hit",k[i],k[left],k[right])
#             left+=1
#             right-=1
#             while left<right and k[left]==k[left-1]:
#                 continue
#             while left <right and k[right]==k[right+1]:

#                 continue

#         elif sum<target:
#             left+=1

#         else:
#             right-=1    


# nums=[3,2,5,6,4]

# nums=[(value,i) for i,value in enumerate(nums)]
# nums.sort()
# target=9


# left=0
# right=len(nums)-1
# while left < right:
#     sum=nums[left][0]+nums[right][0]
#     if sum==target:
#         print(nums[left][1],nums[right][1])
#         left+=1
#         right-=1
#     elif sum<target:
#         left+=1
       
#     else:
#         right-=1



#longest subarray with given sum 

# arr=[1,2,3,1,1,-1]

# k=3
# sum=0
# l=0
# count=0
# for i in range(len(arr)):

#     sum+=arr[i]

#     while sum>k:
#         sum-=arr[l]
#         l+=1
#     if sum==k:

#         count=max(count,i-l+1)

# print(count)


#longest subarray with given sum k=4


# arr=[5,2,2,5,1,1,-1,1,4]

# length=0
# sum=0
# k=4
# prefix={0:-1}
# for r in range(len(arr)):


#     sum+=arr[r]

#     diff=sum-k

#     if diff in prefix:
#         length=max(r-prefix[diff],length)
#     if sum not in prefix:

#         prefix[sum]=r    

# print(length)


# subarray with given sum

# arr=[5,2,3,4,5,6,7,8]


# prefix={
#     0:1
# }
# sum=0
# k=5
# count=0
# for r in range (len(arr)):
#     sum+=arr[r]
#     diff=sum-k
#     if diff in prefix:
#         count+=prefix[diff]
        
#     prefix[diff]=prefix.get(diff,0)+1


# print(prefix)



#no repetate substring ( minimum substring with no repeation)


s1="ABAACBAB"
s2="AA"
need={}
for r in range(len(s2)):
    need[s2[r]]=need.get(s2[r],0)+1



def check_frequency(need,window):

    for r in need:
        if r not in window or window[r] < need[r]:
            return False
    return True
    
l=0
res=""
window={}
k=[]
min_length=900
for r in range(len(s1)):
    window[s1[r]]=window.get(s1[r],0)+1

    while check_frequency(need,window):

        window[s1[l]]-=1

        if window[s1[l]]==0:
            del window[s1[l]]

        max_length=r-l+1


        if min_length> max_length:
            min_length=max_length
            k.append([l,r])
            res=s1[l:r+1]


        l+=1     
print(min_length)
print(res)
print(k)




























