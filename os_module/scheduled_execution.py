from os_module.scheduler import fcfs_scheduling


def get_execution_order(processes):
    scheduled_processes = fcfs_scheduling(processes)
    return scheduled_processes