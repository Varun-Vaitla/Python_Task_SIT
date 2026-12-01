# text="malayal"
# revers=text[::-1]
# if text==revers:
#     print("String is pallindrom")
# else:
#     print("String is not pallindrom")

text=input("enter string: ")
count=0
for i in text.lower():
    if i in "aeiou":
        count += 1
print(f"number of vowels in string is {count}")
    