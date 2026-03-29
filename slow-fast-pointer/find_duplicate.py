arr=[1,2,3,4,2]

slow=arr[0]
fast=arr[0]


while True:

    fast=arr[arr[fast]]
    slow=arr[slow]

    if slow==fast:

        slow=arr[0]

        while fast !=slow:
            fast=arr[fast]
            slow=arr[slow]
        break


print(slow)