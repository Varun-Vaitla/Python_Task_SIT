# n = 5

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(1, 2 * i):
#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# for i in range(n - 1, 0, -1):
#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(1, 2 * i):
#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i*2):
        if k==1 or k==i*2-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

for i in range(4,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(1,i*2):
        if k==1 or k==i*2-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()