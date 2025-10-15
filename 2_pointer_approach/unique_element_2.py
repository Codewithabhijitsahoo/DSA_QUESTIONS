
l=[1,1,2,2,3,3,4,5,8,8,9]
count=0
for i in range (len(l)):
    if l[count]!=l[i]:
        count+=1
        l[count]=l[i]
print(l[:count+1])