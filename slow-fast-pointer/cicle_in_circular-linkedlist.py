# class Node :
#     def __init__(self,data):

#         self.data=data
#         self.next=None



# n1=Node(2)
# n2=Node(-1)
# n3=Node(1)
# n4=Node(2)
# n5=Node(2)

# n1.next=n2
# n2.next=n3
# n3.next=n4
# n4.next=n5


# head=n1

# while head :
#     print(head.data)
#     head=head.next


#check circle in circular
arr=[-2,-1,1,2,2]


def next_index(i):
    return (i+arr[i])%len(arr)

def checking(arr):
    
    for i in range(len(arr)):
        fast=i
        slow=i

        direction=arr[fast]>0
        while True:

            fast=next_index(fast)
            fast=next_index(fast)
            slow=next_index(slow)

            if (arr[slow]>0)!=direction:
                break

            if (arr[fast]>0)!=direction:
                break

            if fast==slow:
            
                if slow==next_index(slow):

                    break

                return True
    return False

print(checking(arr))

