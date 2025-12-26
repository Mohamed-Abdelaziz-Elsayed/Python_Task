num_guess=8
flag=True
while flag:
    you_guess=int(input())
    if (you_guess==num_guess):
        print("Congratultions")
        flag=False
        break
    else :
        print(f"Try Again {you_guess}")