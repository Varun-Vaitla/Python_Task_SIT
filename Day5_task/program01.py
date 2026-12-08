"""
l = [1,2,3,4,5]
# Reverse it using loop only, don't use reverse() or [::-1]
"""
l=[1,2,3,4,5]
a=[]
for i in range(len(l)-1,-1,-1):
    a.append(l[i])
print(a)

