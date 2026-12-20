
def srtf_scheduling(processes):

    processes = [process.copy() for process in processes]

    current_time = 0
    completed = 0
    process_count = len(processes)
    schedule = []

    while completed < process_count:

        available_processes = [
            p for p in processes
            if p["arrival_time"] <= current_time
            and p["remaining_time"] > 0
        ]

        if not available_processes:
            current_time += 1
            continue

        current_process = min(
            available_processes,
            key=lambda p: p["remaining_time"]
        )

        schedule.append(current_process["process_id"])

        current_process["remaining_time"] -= 1
        current_time += 1

        if current_process["remaining_time"] == 0:
            completed += 1

    return schedule
