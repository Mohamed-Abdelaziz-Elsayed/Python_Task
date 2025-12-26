length=int(input())
for i in range(1, length + 1):
    for j in range(length - i):
        print(" ", end="")
    for j in range(i):
        print("*", end="")
    for j in range(i - 1):
        print("*", end="")
    print()

for i in range(length - 1, 0, -1):
    for j in range(length - i):
        print(" ", end="")
    for j in range(i):
        print("*", end="")
    for j in range(i - 1):
        print("*", end="")
    print()