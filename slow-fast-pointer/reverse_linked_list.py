class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
        
    
n1=Node(1)
n2=Node(2)
n3=Node(2)
n4=Node(1)

n1.next=n2
n2.next=n3
n3.next=n4


    
prev=None

curr=n3


while curr:
    nxt=curr.next
    curr.next=prev
    prev=curr
    curr=nxt
    
head=prev
while head:
    print(head.data)
    head=head.next

# find mid

# fast=n1
# slow=n1
# while fast and fast.next:
#     fast=fast.next.next
#     slow=slow.next
    
    
# # print(slow.data)


# prev=slow
# curr=slow.next
# slow.next=None

# while curr:
#     nxt=curr.next
#     curr.next=prev
    
#     prev=curr
#     curr=nxt
    
# head=prev

# while head:
#     print(head.data)
#     head=head.next
    
    
# #comparing 
t=True

head=n1
back=prev

while back:
    if head.data != back.data :
        t=False
        break
    head=head.next
    back=back.next

if  t :
    print("palin")

else:
    print("not")


    
    
    