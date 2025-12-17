print("---------------------------")
print("=====Enrollment System=====")
print("---------------------------")

name = input("Enter your fullname: ")
address = input("Enter your address: ")
age = input("Enter your age: ")

with open("../courses_list.txt","r") as f:
	courses = [line.strip() for line in f if line.strip()]

print("\nAvailable courses: ")
for i, course in enumerate(courses, 1):
	print(f"{i}.{course}")

course_choice = int(input("Select course number: "))
selected_course = courses[course_choice - 1]

with open("../subjects.txt","r") as f:
        subjects = [line.strip() for line in f if line.strip()]

print("\nAvailable subjects: ")
for i, course in enumerate(subjects, 1):
        print(f"{i}.{subjects}")

num_subjects = int(input("How many subjects will you enroll? "))

rate_per_subject = 1700
total_payment = num_subjects * rate_per_subject 

print("=====Enrollment Summary======")
print("-----------------------------")
print("Fullname: ", name)
print("Address: ", address)
print("Age: ", age)
print("Course: ", selected_course)
print("Total subjects: ", num_subjects)
print("Total Payment :PHP ", total_payment)

with open("../student_list.txt","a") as f:
	f.write("Enrolled student\n")
	f.write(f"Fullname: {name}\n")
	f.write(f"Address: {address}\n")
	f.write(f"Age: {age}\n")
	f.write(f"Course: {selected_course}\n")
	f.write(f"Subjects: {num_subjects}\n")
	f.write(f"Total Payement: PHP {total_payment}\n")
	f.write("------------------------------------\n")

print("\nStudent record saved successfully")
