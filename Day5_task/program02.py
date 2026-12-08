"""
nums = [10, 50, 30, 90, 70]
# Find second biggest number WITHOUT using sort() and max()

"""

nums = [10, 50, 30, 90, 70]
biggest = 0
second_biggest =0

for i in nums:
    if i > biggest:
        second_biggest = biggest
        biggest = i

    elif i > second_biggest and i != biggest:
        second_biggest = i

print("Biggest number:", biggest)
print("Second biggest number:", second_biggest)


