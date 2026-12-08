for i in range(1,6):
    for j in range(1,11):
        if j==1 or j==10 or j==i or j==11-i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(5,0,-1):
    for j in range(1,11):
        if j==1 or j==10 or j==i or j==11-i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

