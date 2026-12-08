"""t = (1,2,3,4,5,6,7,8,9,10)
# Count how many even, how many odd in tuple"""

t = (1,2,3,4,5,6,7,8,9,10)
even=0
odd=0
for i in t:
    if i%2==0:
        even +=1
    else:
        odd +=1
print(f"count of even numbers is {even} and count of odd numbers is {odd}")
