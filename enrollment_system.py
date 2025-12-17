print("=== Enrollment System ===")

name = input("Full Name: ")
address = input("Address: ")
age = int(input("Age: "))

courses = ["BSIT", "BSCS", "BSIS"]
print("\nCourses:")
for i, c in enumerate(courses, 1):
  print(f"{i}. {c}")

course_choice = int(input("Select course nummber: "))
selected_course = courses[course_choice - 1]

subjects = int(input("Number of subjects:"))
rate = 1500
total = subjects * rate

print("\n--- Enrollment Summary ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", Selected_course)
print("Subjects:", subjects)
print("Total Payment: P", total)
print("Thank you for enrolling!")
print("Feature branch ready")
