def fcfs_scheduling(processes):
    return sorted(processes, key=lambda p: p["arrival_time"])

from collections import deque


def round_robin_scheduling(processes, time_quantum=2):
    if time_quantum <= 0:
        raise ValueError("Time quantum must be positive")

    queue = deque(
        sorted(processes, key=lambda p: p["arrival_time"])
    )
    schedule = []

    while queue:
        process = queue.popleft()

        execution_time = min(
            process["remaining_time"], time_quantum
        )

        schedule.append({
            "process_id": process["process_id"],
            "execution_time": execution_time
        })

        process["remaining_time"] -= execution_time

        if process["remaining_time"] > 0:
            queue.append(process)

    return schedule