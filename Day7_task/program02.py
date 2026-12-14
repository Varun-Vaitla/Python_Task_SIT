"""
students = {"Arjun":90, "Priya":85, "Sai":95, "Divya":70}
# Who got highest marks? Print name + marks
# Don't use max() directly, use loop

"""
students = {"Arjun":90, "Priya":85, "Sai":95, "Divya":70}
max_marks=0
std_name=""
for name,marks in students.items():
    if marks>max_marks:
        max_marks=marks
        std_name=name
print(std_name,max_marks)
    