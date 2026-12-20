
from os_module.sjf_scheduler import sjf_scheduling


if __name__ == "__main__":

    processes = [
        {"process_id": 1, "burst_time": 6},
        {"process_id": 2, "burst_time": 2},
        {"process_id": 3, "burst_time": 8},
        {"process_id": 4, "burst_time": 3},
        {"process_id": 5, "burst_time": 1}
    ]

    scheduled = sjf_scheduling(processes)

    print("SJF Scheduling Order:\n")

    for process in scheduled:
        print(
            f"Process ID: {process['process_id']} | "
            f"Burst Time: {process['burst_time']}"
        )
