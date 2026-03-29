
# k=[1,2,3,4,5,6]
# target=11
# prev_sum=0
# m=[]

# for i in range(len(k)-2):
#     left=i+1
#     right=len(k)-1
#     while left <right:
#         cureent_sum=k[i]+k[left]+k[right]
#         if abs(cureent_sum-target) <abs(prev_sum-target):
#             prev_sum=cureent_sum
#             m.append((k[i],k[left],k[right]))
#         elif cureent_sum<target:
#             left+=1
#         else:
#             right-=1

# print(f"the closet sum of 3 number to target is {prev_sum}")
# print(m)


arr=[1,3,4,2,2]

fast=arr[0]
slow=arr[0]


while True:
    
    slow=arr[slow]
    fast=arr[arr[fast]]
    
    if fast==slow:
        
        break

slow=arr[0]

while slow!=fast:
    
    slow=arr[slow]
    fast=arr[fast]

print(slow)
      
            
