
def priority_scheduling(processes):

    scheduled_processes = sorted(
        processes,
        key=lambda process: process["priority"]
    )

    return scheduled_processes
