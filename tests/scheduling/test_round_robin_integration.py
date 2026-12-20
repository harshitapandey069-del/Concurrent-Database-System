from os_module.scheduler import round_robin_scheduling
from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)
from os_module.process_database import (
    create_process_record,
    update_process_timing
)

from os_module.execution_logs import save_execution_log

def execute_time_slice(
    database_process_id,
    scheduled_process_id,
    execution_time
):
    update_process_timing(database_process_id, "RUNNING")

    save_execution_log(
        database_process_id,
        f"Process {scheduled_process_id} executed for "
        f"{execution_time} time units"
    )

    print(
        f"Process {scheduled_process_id} executing "
        f"for {execution_time} time units"
    )

if __name__ == "__main__":

    processes = [
        {
            "process_id": 1,
            "arrival_time": 0,
            "remaining_time": 5
        },
        {
            "process_id": 2,
            "arrival_time": 1,
            "remaining_time": 3
        },
        {
            "process_id": 3,
            "arrival_time": 2,
            "remaining_time": 4
        }
    ]
    scheduled = round_robin_scheduling(
        processes,
        time_quantum=2
    )
    database_processes = {}

    for p in processes:
        database_id = create_process_record(None)

        database_processes[p["process_id"]] = database_id

        save_execution_log(
            database_id,
            "Round Robin process ready"
        )
    print("\nRound Robin Multiprocessing Started")

    for item in scheduled:

        database_id = database_processes[item["process_id"]]

        process = create_process(
            execute_time_slice,
            (
                database_id,
                item["process_id"],
                item["execution_time"]
            )
        )

        start_process(process)
        wait_for_process(process)

        if process.exitcode != 0:
            print(f"Process {item['process_id']} failed")
            break

    else:
        for database_id in database_processes.values():
            update_process_timing(database_id, "COMPLETED")
            save_execution_log(database_id, "Round Robin process completed")

        print("Round Robin Scheduling Completed")

    