"take 3 students data in list of dicts and print name + marks"

students=[
  {"name":"varun","age":25,"marks":90},
  {"name":"Arun","age":22,"marks":80},
  {"name":"Tarun","age":27,"marks":40}
 ]

for i in students:
    print(i["name"],i["marks"])