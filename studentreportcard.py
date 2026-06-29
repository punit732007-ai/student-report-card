class studentt():
    def __init__(self):
        self.name = ""
        self.total_marks = 0
        self.percent = 0.0
    def details(self):
        self.name = input("write the name of the student : ")
    def enter_marks(self, subject_name):
        marks = int(input(f"enter the marks for {subject_name} : "))
        self.total(marks)     
    def total(self, marks):
        self.total_marks = self.total_marks + marks
    def percentage(self, num_subjects):
        max_marks = num_subjects * 100
        self.percent = (self.total_marks / max_marks) * 100        
    def grade(self):
        print(f"\nResult for {self.name}")
        print(f"Total Marks: {self.total_marks}")
        print(f"Percentage: {self.percent}%")      
        if self.percent <= 100 and self.percent >= 90:
            print("a+ grade")
        elif self.percent < 90 and self.percent >= 80:
            print("a grade")
        elif self.percent < 80 and self.percent >= 70:
            print("b+ grade")
        elif self.percent < 70 and self.percent >= 60:
            print("b grade")
        elif self.percent < 60 and self.percent >= 50:
            print("c grade")
        elif self.percent < 50 and self.percent >= 40:
            print("d grade")
        elif self.percent < 40 and self.percent >= 0:
            print("fail ")
        else:
            print("invalid input")
i = int(input("enter the no of students: "))
k = int(input("enter the no of subjects: "))
subject_names = []
for sub in range(k):
    name = input(f"Enter the name of subject {sub + 1}: ")
    subject_names.append(name)
all_students = []
for j in range(i):
    print(f"\nEntering details for Student {j + 1}")
    student = studentt() 
    student.details()  
    for sub_name in subject_names:
        student.enter_marks(sub_name)      
    student.percentage(k) 
    all_students.append(student)
print("\nFINAL RESULTS")
for student in all_students:
    student.grade()