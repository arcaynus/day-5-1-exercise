# 🚨 Don't change the code below 👇
student_heights = input("Input a list of student heights ").split()
for n in range(0, len(student_heights)):
  student_heights[n] = int(student_heights[n])
# 🚨 Don't change the code above 👆
print(student_heights)

#Write your code below this row 👇
total = 0
count = 0
for height in student_heights:
  total += height
  count += 1

print(total)
print(f"Average height: {str(round(total/len(student_heights)))}")


