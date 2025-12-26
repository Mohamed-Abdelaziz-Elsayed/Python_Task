init_num=1500
last_num=2700
mylist=[]
for i in range(init_num,last_num+1):
    if i%7==0 and i%5==0:
        mylist.append(i)
print(mylist)