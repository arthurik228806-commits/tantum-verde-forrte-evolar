class Student(object):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


alex = Student('Alex', 14)

alex.info()