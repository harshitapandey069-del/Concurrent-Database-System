
import threading

from os_module.thread_synchronization import SharedResource


if __name__ == "__main__":

    account = SharedResource()

    def deposit_task():
        for _ in range(1000):
            account.deposit(10)

    def withdraw_task():
        for _ in range(1000):
            account.withdraw(10)

    t1 = threading.Thread(target=deposit_task)
    t2 = threading.Thread(target=withdraw_task)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Final Balance:", account.get_balance())
