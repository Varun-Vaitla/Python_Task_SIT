"""
t = (10, 20, 30, 40)
# Change 30 to 300, but you cannot change tuple directly
# Convert to list, change, convert back to tuple

"""
t = (10, 20, 30, 40)
l=list(t)
# l.remove(30)
# l.insert(2,300)
# t=tuple(l)
# print(t)

l[2]=300
t=tuple(l)
print(t)