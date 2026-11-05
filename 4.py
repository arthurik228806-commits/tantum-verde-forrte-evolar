import random

lass BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def show_balance(self):
        print({f"Balance: ${self.balance}"]  +S(amount")

    def deposit(self, amount):
        self.balance += amount
        print(f"[{self.account_number}] +${amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"[{self.account_number}] -${amount}")
        else:
            print("Not enough money")

    class Bank:
        def __init__(self, name):
            self.name = name

        def send(self, account1: BankAccount, account2: BankAccount, amount: int):
            if account1.balance >= amount:
                account1.withdraw(amount)
                account2.deposit(amount)
            else:
                print("Not enough money")


class Student():

    def __init__(self, name, age, bankAccount: BankAccount):
        self.name = name
        self.age = age
        self.skills = 1
        self.money = 100
        self.bankAccount = bankAccount

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.skills = 1
        self.money = 100

    def info(self):
        print(f"My name is {self.name} and I am {self.age} years old.")
        print(f"Skills: {self.skills}")
        print(f"Money: ${self.money}")

    def study(self):
        self.skills += 1
        print("Time to study 🧑‍🎓📚")

    def chill(self):
        self.skills -= 0.5
        expenses = random.randint(25, 100)
        if expenses <= self.money:
            self.money -= expenses
        else:
            self.bankAccount.withdraw(expenses)
        print("Chilling ... 😎🍵")

    def work(self):
        income = 50 + random.randint(0, 50)
        amount = random.randint(0, income)
        self.bankAccount.deposit(amount)
        self.money += (income - amount)
        print("Hard working ... 👷‍♂️💪")

alex = Student('Alex', 12)
alex.info()

mono = BankAccount("mono", 100)
alex = Student('Alex', 12, mono)
alex.info()

for day in range(366):
    alex_choice = random.randint(1, 3)

    if alex_choice == 1:
        alex.study()
    elif alex_choice == 2:
        alex.chill()
    else:
        alex.work()

alex.age += 1
alex.info()