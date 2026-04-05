# ── Problem 1 — Vehicle / Car / Bicycle ───────────────────────────────────────
class Vehicle:
    def drive(self):
        return "Driving a vehicle"


class Car(Vehicle):
    def drive(self):
        return "Driving a car"


class Bicycle(Vehicle):
    def drive(self):
        return "Riding a bicycle"


# ── Problem 2 — Person / Student / Employee ───────────────────────────────────
class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old, living at {self.address}."


class Student(Person):
    def __init__(self, name, age, address, field_of_study):
        super().__init__(name, age, address)
        self.field_of_study = field_of_study

    def introduce(self):
        return f"Hi, I'm {self.name}, a student in {self.field_of_study}."


class Employee(Person):
    def __init__(self, name, age, address, company):
        super().__init__(name, age, address)
        self.company = company

    def introduce(self):
        return f"Hi, I'm {self.name}, I work at {self.company}."


# ── Problem 3 — BankAccount / SavingsAccount ──────────────────────────────────
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
            return False
        self.balance -= amount
        return True

    def transfer(self, amount, destination):
        if amount > self.balance:
            return False
        self.balance -= amount
        destination.deposit(amount)
        return True

    def __repr__(self):
        return f"Account({self.account_number}, balance={self.balance})"


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0, interest_rate=0.05):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self.balance += self.balance * self.interest_rate

    def check_balance(self):
        return f"Account {self.account_number}: €{self.balance:.2f}"


# ── Quick tests ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Problem 1
    for v in [Vehicle(), Car(), Bicycle()]:
        print(v.drive())

    # Problem 2
    p = Person("Alice", 30, "Paris")
    s = Student("Bob", 20, "Lyon", "Computer Science")
    e = Employee("Carol", 35, "Marseille", "Google")
    for obj in [p, s, e]:
        print(obj.introduce())

    # Problem 3
    acc1 = BankAccount("001", 1000)
    acc2 = SavingsAccount("002", 500, interest_rate=0.1)

    acc1.transfer(200, acc2)
    print(acc1)              # balance 800
    print(acc2.check_balance())  # balance 700

    acc2.add_interest()
    print(acc2.check_balance())  # balance 770
