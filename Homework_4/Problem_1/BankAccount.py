import threading

class BankAccount:
    def __init__(self, account_id, balance):
        self.account_id = account_id
        self.balance = balance
        self.lock = threading.Lock()

    def withdraw(self, amount):
        self.lock.acquire()
        try:
            self.balance -= amount
        finally:
            self.lock.release()

    def deposit(self, amount):
        self.lock.acquire()
        try:
            self.balance += amount
        finally:
            self.lock.release()

def transfer(from_account, to_account, amount):
    from_account.withdraw(amount)
    to_account.deposit(amount)