def grade(marks):
    if marks>=90:
        return "A"
    elif marks>=80:
        return "B"
    elif marks>=70:
            return "c"
    elif marks>=60:
            return "D"
    elif marks>=40:
          return "Pass"
    else:
          return "Fail"

result=grade(66)
print(result)