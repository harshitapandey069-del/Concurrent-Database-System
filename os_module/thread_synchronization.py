
import threading


class SharedResource:

    def __init__(self):
        self.balance = 1000
        self.lock = threading.Lock()

    def deposit(self, amount):

        with self.lock:
            self.balance += amount

    def withdraw(self, amount):

        with self.lock:
            if self.balance >= amount:
                self.balance -= amount
            else:
                print("Insufficient Balance")

    def get_balance(self):

        with self.lock:
            return self.balance
