#Inheritance example in Python

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    def is_adult(self):
        return self.age >= 18

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def greet(self):
        return f"Hello, my name is {self.name}, I am {self.age} years old and my student ID is {self.student_id}."

student1 = Student("Bob", 20, "S12345")
print(student1.greet())