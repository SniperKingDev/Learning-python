#fonction qui va permettre de dire si un éleve est admis ou non
def grade_admis(grade):
  if grade == 10 or grade == 11 or grade == 12 or grade == 13:
    return "admis mais tu peux faire mieux"
  elif grade >= 14:
    return "admis avec mention"
  elif grade >= 16:
    return "admis avec mention très bien"
  else:
    return "non admis"

grade = float(input("Enter your grade: "))
result = grade_admis(grade)
print(f"Your result is: {result}")