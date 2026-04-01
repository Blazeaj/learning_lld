#Encapsulation is one of the four fundamental principles of Object-Oriented Programming (OOP).
#It is the practice of bundling data (variables) and methods that operate on that data into a single unit (class) 
#while restricting direct access to the internal details.
#Encapsulation helps in data protection, modularity, and maintainability of the code.

class BankAccount:
    def __init__(self, account_user, balance=0):
        self.__account_user = account_user
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount




User1= BankAccount("John", 1000)
print(User1.get_balance())
User1.deposit(500)
print(User1.get_balance())
print(User1.balance)
    