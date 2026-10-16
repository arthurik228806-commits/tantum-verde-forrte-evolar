class Student(object):

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.skills = 1
        self.money = 100

    def info(self):
        print(f"My name is {self.name} and I am {self.age} years old.")
        print(f"Skills: {self.skills}")
        print(f"Money: {self.money}")

    def study(self):
        self.skills += 1
        print("Time to study ")

    def chill(self):
        self.skills -= 0.5
        self.money -= 50
        print("Chilling ")

    def work(self):
        self.skills += 0.5
        self.money += 30
        print("Hard working ")

alex = Student('Alex', 12)
john = Student('John', 13)

alex.info()
john.info()