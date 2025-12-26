length=int(input())
for i in range (int(length/2)):
    for j in range(i+1):
        print("*",end="")
    print()
for k in range(int(length/2),0,-1):
    for m in range (k-1,0,-1):
        print("*",end="")
    print() 
    