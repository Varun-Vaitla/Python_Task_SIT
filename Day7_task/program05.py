"""
d = {"Arjun":90, "Priya":85, "Sai":95}
# Sort by marks high to low
# Output: [('Sai',95), ('Arjun',90), ('Priya',85)]
# Hint: Use sorted() with lambda - Interview Question

"""
d = {"Arjun":90, "Priya":85, "Sai":95}
s=sorted(d.items(),reverse=True)
print(s)