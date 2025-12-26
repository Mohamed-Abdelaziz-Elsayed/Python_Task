sum=0
count=0
while True:
    num=int(input())
    if num!=0:
        count+=1
        sum+=num
    else:
        break
print(sum)
if count != 0:
    print(sum / count)
else:
 print("Error")
