class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print("My name is", self.name)
        print("I am", self.age, "years old.")
    def study(self, subject):
        print(self.name, "is studying", subject)

student1 = Student("Ayaan", 13)
student2 = Student("Alex", 14)
student1.introduce()
student1.study("Python")

print()
student2.introduce()
student2.study("Science")