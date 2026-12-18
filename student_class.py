class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def is_pass(self):
        return self.marks > 40


    def __str__(self):
        return f"{self.name}: {self.marks}"

def read_students(filename):
    students = []
    with open(filename) as f:
        for line in f:
            parts = line.strip().split(",")
            students.append(Student(parts[0],int(parts[1])))
    return students


def get_average(students):
    if not students:
        return 0
    total = 0
    for s in students:
        total += s.marks
    return total/len(students)


def get_topper(students):
    if not students:
        return None
    topper = students[0]
    for s in students:
        if s.marks > topper.marks:
            topper = s
    return topper


def count_passing(students):
    passing=0
    for s in students:
        if s.is_pass():
            passing += 1

    return passing


data = read_students("student.txt")


print(get_average(data))
print(count_passing(data))
print(get_topper(data))