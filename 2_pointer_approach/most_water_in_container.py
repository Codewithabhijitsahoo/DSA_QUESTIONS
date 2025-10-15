
l=[1,2,3,4,5,6]
max_area=0
left=0
right=len(l)-1
# 2-pointer approach
while left<right:
    width=right-left
    height=min(l[left],l[right])
    area=height*width

    if area > max_area:
        max_area=area

    if l[left]<l[right]:
        left+=1

    else:
        right-=1
print(max_area)                