class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
        
    
n1=Node(1)
n2=Node(2)
n3=Node(3)
n4=Node(4)
n5=Node(5)


n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n5

# head=n1
# while head :
#     print(head.data)
#     head=head.next


fast=n1
slow=n1

while fast and fast.next :
    fast=fast.next.next
    slow=slow.next


cur=slow.next
prev=None
slow.next=None

while cur :
    nxt=cur.next
    cur.next=prev
    prev=cur
    cur=nxt

head=prev

# while head:
#     print(head.data)
#     head=head.next


    

first,second=n1,prev
while second :

    nxt1=first.next
    nxt2=second.next

    first.next=second
    second.next=nxt1

    first=nxt1
    second=nxt2


k=n1
while k :
    print(k.data)
    k=k.next

    