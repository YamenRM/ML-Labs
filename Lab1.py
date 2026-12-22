Grades = [98, 85, 55, 60, 64, 76, 95, 89, 74, 91]

avg = sum(Grades) / len(Grades)

max_grade = max(Grades)
min_grade = min(Grades)

num_students_passed = len([grade for grade in Grades if grade >= 60])

print("Average Grade:", avg)
print("Maximum Grade:", max_grade)
print("Minimum Grade:", min_grade)
print("Number of Students Passed:", num_students_passed)
