from os_module.scheduled_execution import get_execution_order
from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)


from os_module.execution_logs import save_execution_log

from dbms_module.transactions import (
    deposit,
    withdraw,
    transfer
)
from os_module.process_database import (
    create_process_record,
    update_process_timing,
    update_process_transaction_id
)
def execute_task(process_id, transaction_type, account_id,
                 amount, target_account_id=None):

    try:
        update_process_timing(process_id, "RUNNING")
        save_execution_log(process_id, "Process started")

        if transaction_type == "DEPOSIT":
            transaction_id = deposit(account_id, amount)

        elif transaction_type == "WITHDRAW":
            transaction_id = withdraw(account_id, amount)

        elif transaction_type == "TRANSFER":
            transaction_id = transfer(
                account_id, target_account_id, amount
            )

        else:
            raise ValueError("Invalid transaction type")

        update_process_transaction_id(process_id, transaction_id)

        update_process_timing(process_id, "COMPLETED")
        save_execution_log(
            process_id,
            f"{transaction_type} successful. Transaction ID: {transaction_id}"
        )

        print(
            f"Process {process_id}: {transaction_type} successful. "
            f"Transaction ID: {transaction_id}"
        )

    except Exception as e:
        update_process_timing(process_id, "FAILED")
        save_execution_log(process_id, f"Process failed: {e}")

        print(f"Process {process_id}: {e}")
        raise

if __name__ == "__main__":

    processes = [
        {"process_id": 1, "arrival_time": 3},
        {"process_id": 2, "arrival_time": 1},
        {"process_id": 3, "arrival_time": 2}
    ]
    transaction_tasks = [
        ("DEPOSIT", 1, 100, None),
        ("WITHDRAW", 1, 50, None),
        ("TRANSFER", 1, 100, 2)
    ]

    scheduled = get_execution_order(processes)

    print("FCFS Execution Order:")

    for process in scheduled:
        print("Process ID:", process["process_id"])
    print("\nFCFS Execution Started")

    for p, task in zip(scheduled, transaction_tasks):

        transaction_type, account_id, amount, target_id = task

        process_id = create_process_record(None)

        save_execution_log(process_id, "Process ready")

        process = create_process(
            execute_task,
            (process_id, transaction_type, account_id,
             amount, target_id)
        )

        start_process(process)
        wait_for_process(process)

        if process.exitcode != 0:
            print(f"Process {process_id} failed")

    print("All processes completed")