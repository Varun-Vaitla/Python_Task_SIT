"chack if name key exist in dict or not using in"

student={"name":"varun","age":25,"marks":90}
# for i in student.keys():
#     if i=="name":
#         print("name key is there in student dict")
#     else:
#         print("name key is not there in student dict")

if "name" in student:
    print("name key is present")
else:
    print("name key is not present")    