mylist_1=list(map(int,input().split()))
mylist_2=list(map(int,input().split()))
length_1=len(mylist_1)
length_2=len(mylist_2)
for i in range(0,length_1):
    for j in range (0,length_2):
        if mylist_2[j]==mylist_1[i]:
            print(mylist_2[j])