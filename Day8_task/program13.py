"""
# Function: get_evens(lst) - Return only even numbers list
# Input: [1,2,3,4,5,6] -> Output: [2,4,6]
"""
def get_even(l):
    even=[]
    for i in l:
        if i%2==0:
            even.append(i)
    return even

result=get_even([1,2,3,4,5,6])
print(result)