# """
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 

# """
# for i in range(1,6):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()

# """
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 

# """
# for i in range(1,6):
#     print("* "*i)

# print("......................................................")
# """
# * * * * * 
# * * * * 
# * * * 
# * * 
# * 

# """

# for i in range(5,0,-1):
#     print("* "*i)

# print(".......................................................")
# """
#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * * 


# """

# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()

# print("..................................................")
# """
# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         * 

# """
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()

# print(".................................")
# """
# *           
# * *         
# * * *       
# * * * *     
# * * * * * 

# """

# for i in range(5,0,-1):
#     for j in range(6-i):
#         print("*",end=" ")
#     for k in range(i):
#         print(" ",end=" ")
#     print()

# for i in range(1,6):
#     for j in range(6-i):
#         print("*",end=" ")
#     for k in range(i):
#         print(" ",end=" ")
#     print()

# print("................................................")
# """
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 

# """
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(1,i*2):
#         print("*",end=" ")
#     print()

# print("................................................")
# """
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 
# """
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(1,i*2):
#         print("*",end=" ")
#     print()
# print(".....................................................")

# """
#         * 
#       *   * 
#     *       * 
#   *           * 
# *               * 
#   *           * 
#     *       * 
#       *   * 
#         * 


# """
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(1,i*2):
#         if k==1 or k==i*2-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# for i in range(4,0,-1):
#     for j in range(5-i):
#         print(" ",end=" ")
#     for k in range(1,i*2):
#         if k==1 or k==i*2-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# print("..............................")
# """
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# """

# for i in range(1,6):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()

# print("......................................")

# for i in range(1,6):
#     for j in range(1,6):
#         if i==1 or i==5 or j==1 or j==5:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# print("...........................................")
# """
# *         
# * *       
# *   *     
# *     *   
# * * * * * 

# """
# for i in range(1,6):
#     for j in range(1,6):
#         if i==5 or j==1 or j==i:
#            print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
   
# print("...........................")
# for i in range(1,6):
#     for j in range(1,6):
#         print(f"{i}",end=" ")
#     print()

# print("........................")
# """
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 

# """
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(f"{j}",end=" ")
#     print()

# print("...................................")
# """
# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 
# 11 12 13 14 15 

# """
# count=1
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(f"{count}",end=" ")
#         count += 1
#     print()

for i in range(1,6):
    for j in range(1,6):
        if j==1  or i==5 or j==i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()