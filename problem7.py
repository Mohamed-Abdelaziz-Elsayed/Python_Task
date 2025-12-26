mylist=list(map(int,input().split()))
length=len(mylist)
count_even=0
count_odd=0
for i in range(0,length):
    if mylist[i]%2==0:
        count_even+=1
    else:
        count_odd+=1
print(f"Number of even Numbers={count_even}")
print(f"Number of odd Numbers={count_odd}")