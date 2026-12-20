from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)
from dbms_module.transactions import withdraw


def withdraw_task():
    try:
        withdraw(1, 5000)
        print("Withdrawal successful")
    except ValueError as e:
        print("Withdrawal rejected:", e)


if __name__ == "__main__":

    processes = []

    for i in range(3):
        process = create_process(withdraw_task)
        processes.append(process)
        start_process(process)

    for process in processes:
        wait_for_process(process)

    print("All processes completed")