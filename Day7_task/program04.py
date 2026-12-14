"""
marks = {"Arjun":90, "Priya":35, "Sai":75, "Divya":28}
# Pass >= 40, Fail < 40
# Output: {'Pass': ['Arjun','Sai'], 'Fail': ['Priya','Divya']}
"""
marks = {"Arjun":90, "Priya":35, "Sai":75, "Divya":28}
p_names=[]
f_names=[]
result={}
for i,j in marks.items():
    if j>=40:
        p_names.append(i)
    else:
        f_names.append(i)

result.update({"pass":p_names, "Fail":f_names})
print(result)