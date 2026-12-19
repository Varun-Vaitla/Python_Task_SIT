def analyze_list(l):
    total1=sum(l)
    min1=min(l)
    max1=max(l)
    avg1=sum(l)/len(l)
    return total1,min1,max1,avg1

total,min,max,avg=analyze_list([10,20,30,40,50])
print("totla :",total)
print("min :",min)
print("max :",max)
print("avg :",avg)