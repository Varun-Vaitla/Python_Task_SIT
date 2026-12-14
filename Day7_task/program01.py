s="mani is good mani is best"
# l=s.split(" ")
# word=set({})
# print(type(word))
# for i in l:
   
#     c=l.count(i)
#     print(c,"=>",i)
# print(word)

words=s.split(" ")
result={}

for word in words:
    if word in result:
        result[word] += 1
    else:
        result[word]=1

print(result)
