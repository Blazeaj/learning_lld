from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):
    def __init__(self, brand):
        self.brand = brand
    
    @abstractmethod
    def start(self):
        pass  # Abstract method (must be implemented by subclasses)
    
    def display_brand(self):
        print(f"Brand: {self.brand}")

# Subclass implementing the abstract method
class Car(Vehicle):
    def start(self):
        print("Car is starting...")

# Usage
my_car = Car("Toyota")
my_car.display_brand()
my_car.start()


class Payment(ABC):
    def __init__(self,amount):
        self.amount = amount
    
    @abstractmethod
    def pay(self):
        pass

class CreditCardPayment(Payment):
    def pay(self):
        print(f"Processing credit card payment...: {self.amount}")

class DebitCardPayment(Payment):
    def pay(self):
        print(f"Processing debit card payment...: {self.amount}")

class BankTransferPayment(Payment):
    def pay(self):
        print(f"Processing bank transfer payment...: {self.amount}")


ccpayment = CreditCardPayment(100)
ccpayment.pay()

debitpayment = DebitCardPayment(120)
debitpayment.pay()

bankpayment = BankTransferPayment(150)
bankpayment.pay()