from os_module.process_filter import get_processes_by_status
if __name__ == "__main__":

    status = input(
        "Enter process status (READY/RUNNING/WAITING/COMPLETED/FAILED): "
    ).upper()

    processes = get_processes_by_status(status)

    print(f"\nProcesses with status {status}:\n")

    for process in processes:
        print(process)