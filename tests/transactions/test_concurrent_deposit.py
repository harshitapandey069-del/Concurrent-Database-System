from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)
from dbms_module.transactions import deposit


def deposit_task():
    deposit(1, 1000)


if __name__ == "__main__":

    processes = []

    for i in range(3):
        process = create_process(deposit_task)
        processes.append(process)
        start_process(process)

    for process in processes:
        wait_for_process(process)

    if all(process.exitcode == 0 for process in processes):
        print("All deposits successful")
    else:
        print("One or more deposits failed")