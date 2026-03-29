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
n5.next=n3

slow=n1
fast=n1


while fast and fast.next:
    fast=fast.next.next
    slow=slow.next
    if slow == fast :
        slow=n1

        while fast!=slow:
            slow=slow.next
            fast=fast.next
        break


count=1
head=slow.next
while  head.data!=slow.data:
    count+=1
    head=head.next

print(count)