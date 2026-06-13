
grades = {
    "Alice": 88,
    "Bob": 75,
    "Charlie": 92,
    "David": 64,
    "Eva": 81
}


total = 0

for score in grades.values():
    total += score

average = total / len(grades)
print("Class Average:", average)

top_student = max(grades, key=grades.get)
bottom_student = min(grades, key=grades.get)

print("Top Scorer:", top_student, "-", grades[top_student])
print("Bottom Scorer:", bottom_student, "-", grades[bottom_student])


name = input("Enter a student name to look up: ")

score = grades.get(name, "Student not found")
print("Score:", score)