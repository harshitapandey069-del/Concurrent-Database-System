
def sjf_scheduling(processes):

    scheduled_processes = sorted(
        processes,
        key=lambda process: process["burst_time"]
    )

    return scheduled_processes
