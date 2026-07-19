#Multiple Inheritance in Python

class A:
    def show(self):
        print("Method A from class A")

class B:
    def show(self):
        print("Method B from class B")

class C(B, A):
    def __init__(self):
        pass        

obj = C()
obj.show()  # This will call the show method from class C