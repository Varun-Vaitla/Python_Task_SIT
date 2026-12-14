"""
d = {"a":10, "b":20, "c":10, "d":30}
# Remove duplicate value 10, keep first only
# Final: {"a":10, "b":20, "d":30}
"""
d = {"a":10, "b":20, "c":10, "d":30}
print(d)
l=[]
d1={}
for key,value in d.items():
    if value not in l:
        l.append(value)
        d1.update({f"{key}":value})
print(d1)

    
    
