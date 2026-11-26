first_name = "Brian"
surname = "Ochieng"
age = 21
course = "Computer Science"
admission_no = "ADM/2024/0147"
is_enrolled = True

print(" Variable Types")
print(first_name, type(first_name))
print(surname, type(surname))
print(age, type(age))
print(course, type(course))
print(admission_no, type(admission_no))
print(is_enrolled, type(is_enrolled))

print(" Student Details")
user_first = input("Enter first name: ")
user_surname = input("Enter surname: ")
age_input = input("Enter age: ")
user_course = input("Enter course: ")

print("Student Profile")
print(f"Name    : {user_first} {user_surname}")
print(f"Age     : {age_input}")
print(f"Course  : {user_course}")


try:
    age_int = int(age_input)
except ValueError:
    print("Warning: age was not a valid number. Defaulting to 0.")
    age_int = 0

marks = []
for i in range(1, 4):
    mark_input = input(f"Enter mark {i}: ")
    try:
        marks.append(float(mark_input))
    except ValueError:
        print(f"Invalid mark '{mark_input}'. Using 0 instead.")
        marks.append(0.0)

print(f"Age converted to int: {age_int} ({type(age_int)})")
print(f"Marks recorded: {marks}")

full_name = f"{user_first.strip()} {user_surname.strip()}"
full_name = full_name.title()

print("String Operations")
print(f"Full name (title case): {full_name}")
print(f"Characters in full name: {len(full_name)}")
print(f"Course in uppercase: {user_course.upper()}")

total = sum(marks)
average = total / len(marks)
pass_threshold = 50
has_passed = average >= pass_threshold
print("Marks Summary")
print(f"Total marks  : {total}")
print(f"Average mark : {average:.2f}")
print(f"Passed (>=50%)? {has_passed}")

print("=" * 40)
print("       STUDENT REPORT CARD")
print("=" * 40)
print(f"Name         : {full_name}")
print(f"Admission No : {admission_no}")
print(f"Course       : {user_course.upper()}")
print(f"Age          : {age_int}")
print("-" * 40)
for i, m in enumerate(marks, start=1):
    print(f"Mark {i}       : {m}")
print("-" * 40)
print(f"Total        : {total}")
print(f"Average      : {average:.2f}")
print(f"Status       : {'PASS' if has_passed else 'FAIL'}")
print("=" * 40)