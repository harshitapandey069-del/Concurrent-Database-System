from os_module.scheduler import (
    fcfs_scheduling,
    round_robin_scheduling
)

processes = [
    {"process_id": 1, "arrival_time": 0, "remaining_time": 5},
    {"process_id": 2, "arrival_time": 1, "remaining_time": 3},
    {"process_id": 3, "arrival_time": 2, "remaining_time": 4}
]

print("FCFS Scheduling:")

for process in fcfs_scheduling(processes):
    print("Process ID:", process["process_id"])

print("\nRound Robin Scheduling:")

schedule = round_robin_scheduling(processes, 2)

for item in schedule:
    print(item)