
# Question 1: Bank Account System
# -------------------------------

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number   
        self.__balance = balance                 

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0, interest_rate=0.05):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate
        print(f"Interest earned: {interest}")
        return interest


class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0, minimum_balance=1000):
        super().__init__(account_number, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if self.get_balance() - amount >= self.minimum_balance:
            super().withdraw(amount)
        else:
            print("Cannot withdraw. Minimum balance requirement not met.")


savings = SavingsAccount("SA123", 5000, 0.04)
savings.deposit(1000)
savings.calculate_interest()

current = CurrentAccount("CA456", 2000, 1000)
current.withdraw(1200)  
current.withdraw(900)            



# Question 2: Employee Management
# -------------------------------

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class RegularEmployee(Employee):
    def __init__(self, name, salary, bonus=0):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


class ContractEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Manager(Employee):
    def __init__(self, name, salary, allowance=0):
        super().__init__(name, salary)
        self.allowance = allowance

    def calculate_salary(self):
        return self.salary + self.allowance

emp1 = RegularEmployee("Priya", 30000, 5000)
emp2 = ContractEmployee("Pranish", 500, 40)
emp3 = Manager("Arun", 50000, 10000)

print(emp1.name, "Salary:", emp1.calculate_salary())
print(emp2.name, "Salary:", emp2.calculate_salary())
print(emp3.name, "Salary:", emp3.calculate_salary())


# Problem 3: Vehicle Rental System
# --------------------------------

class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, days):
        return self.rental_rate * days


class Car(Vehicle):
    def __init__(self, model, rental_rate, luxury_tax=500):
        super().__init__(model, rental_rate)
        self.luxury_tax = luxury_tax

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.luxury_tax


class Bike(Vehicle):
    def __init__(self, model, rental_rate, helmet_fee=50):
        super().__init__(model, rental_rate)
        self.helmet_fee = helmet_fee

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.helmet_fee


class Truck(Vehicle):
    def __init__(self, model, rental_rate, load_fee=1000):
        super().__init__(model, rental_rate)
        self.load_fee = load_fee

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.load_fee


car = Car("Innova", 2000)
bike = Bike("YamahaFZ", 500)
truck = Truck("Bajaj", 5000)

print("Car rental:", car.calculate_rental(3))
print("Bike rental:", bike.calculate_rental(2))
print("Truck rental:", truck.calculate_rental(5))
