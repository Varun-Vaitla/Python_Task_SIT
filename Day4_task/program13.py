# for i in range(1,6):
#     for j in range(1,10):
#         if j==1 or j==9 or j<=i or j>=10-i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# for i in range(4,0,-1):
#     for j in range(1,10):
#         if j==1 or j==9 or j<=i or j>=10-i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
for i in range(5,0,-1):
    print("*"*i)

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()

for i in range(4,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i*2):
        print("*",end=" ")
    print()

for i in range(4,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i*2):
        print("*",end=" ")
    print()

for i in range(1,6):
    for j in range(1,10):
        if j==1 or j==9 or j<=i or j>=10-i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

for i in range(4,0,-1):
    for j in range(1,10):
        if j==1 or j==9 or j<=i or j>=10-i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()