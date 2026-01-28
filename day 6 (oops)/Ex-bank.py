# super() -> used to call parent class methods in child class

class Bank:
    def __init__(self, name, age, accountNo, phoneNo, address, balance):
        self.name = name
        self.age = age
        self.__accountNo = accountNo
        self.phoneNo = phoneNo
        self.address = address
        self.__balance = balance
        
    def deposite(self):
            self.amount = int(input("Enter amount to be deposited: "))
            print(f"Amount {self.amount} deposited successfully to the account number {self.__accountNo}")
            print(f"current balance : {self.amount + self.__balance}")
        
    def withdraw(self):
            self.withdrawAmt = int(input("Enter amount to be withdrawn: "))
            print(f"Amount {self.amount} withdrawn successfully from the account number {self.__accountNo}")

    def totalBalance(self):
            print(f"Account Balance: {(self.__balance + self.amount) - self.withdrawAmt}")

b = Bank("ishank", 20, 1234567891, 9982510888, "alwar", 10000)
print(f"name : {b.name}")
print(f"age : {b.age}")
print(f"phone number : {b.phoneNo}")
print(f"Address : {b.address}")

b.deposite()
b.withdraw()
b.totalBalance()


