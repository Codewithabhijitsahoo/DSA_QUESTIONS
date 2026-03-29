

def get_happy(n):
    count=0

    while n!=0:
        rem=n%10
        count+=rem*rem
        n=n//10

    return count




fast=24
slow=24
while True :

    slow=get_happy(slow)
    fast=get_happy(get_happy(fast))
    

    if fast==1:
        print("found")
        break
    elif fast==slow:
        print("not")
        break



    