
from os_module.srtf_scheduler import srtf_scheduling


if __name__ == "__main__":

    processes = [
        {
            "process_id": 1,
            "arrival_time": 0,
            "remaining_time": 7
        },
        {
            "process_id": 2,
            "arrival_time": 2,
            "remaining_time": 4
        },
        {
            "process_id": 3,
            "arrival_time": 4,
            "remaining_time": 1
        },
        {
            "process_id": 4,
            "arrival_time": 5,
            "remaining_time": 4
        }
    ]

    schedule = srtf_scheduling(processes)

    print("SRTF Scheduling Order:\n")

    print(" -> ".join(map(str, schedule)))
