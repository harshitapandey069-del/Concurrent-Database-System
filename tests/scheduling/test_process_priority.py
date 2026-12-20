
from os_module.process_priority import priority_scheduling


if __name__ == "__main__":

    processes = [
        {"process_id": 1, "priority": 3},
        {"process_id": 2, "priority": 1},
        {"process_id": 3, "priority": 4},
        {"process_id": 4, "priority": 2}
    ]

    scheduled = priority_scheduling(processes)

    print("Priority Scheduling Order:\n")

    for process in scheduled:
        print(
            f"Process ID: {process['process_id']} | "
            f"Priority: {process['priority']}"
        )
