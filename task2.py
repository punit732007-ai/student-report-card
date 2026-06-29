values = {"names": []}
subject = {"sname": []}
marks = {"marks": []}
count = int(input("Enter how many students you want to enter: "))
for i in range(count):
    name = input(f"Enter name for student {i+1}: ")
    values["names"].append(name)
while True:
    num_subjects = int(input("Enter how many subjects (Max 6): "))
    if 1 <= num_subjects <= 6:
        break
    print("subjects enter value must be between 1 to 6 .")
print("\nEnter the names of subjects: ")
for i in range(num_subjects):
    sub_name = input(f"Enter subject {i+1} name: ")
    subject["sname"].append(sub_name)
print("\nEnter the marks (Max 100 per subject): ")
for i in range(count):
    student_marks_list = [] 
    print(f"\n Enter marks for {values['names'][i]}:")
    for j in range(num_subjects):
        s_name = subject['sname'][j]
        while True:
            m = int(input(f"  {s_name}: "))
            if 0 <= m <= 100:
                student_marks_list.append(m)
                break
            print(" marks muust be in range of 0 to 100.")
    marks["marks"].append(student_marks_list)
print("Name".ljust(12), end="") 
for sub in subject["sname"]:
    print(sub.ljust(10), end="")
print("Total".ljust(10), end="")
print("Per(%)".ljust(10), end="")
print("Grade".ljust(10), end="")
print()
for i in range(count):
    print(values["names"][i].ljust(12), end="")
    current_student_marks = marks["marks"][i]
    for m in current_student_marks:
        print(str(m).ljust(10), end="")
    total_obtained = sum(current_student_marks)
    max_total = num_subjects * 100
    percentage = (total_obtained / max_total) * 100
    grade = ""
    if 90 <= percentage <= 100:
        grade = "A+"
    elif 80 <= percentage < 90:
        grade = "A"
    elif 70 <= percentage < 80:
        grade = "B+"
    elif 60 <= percentage < 70:
        grade = "B"
    elif 50 <= percentage < 60:
        grade = "C"
    elif 40 <= percentage < 50:
        grade = "D"
    else:
        grade = "Fail"
    print(str(total_obtained).ljust(10), end="")
    print(str(round(percentage, 2)).ljust(10), end="")
    print(grade.ljust(10), end="")
    
    print() 
