from os_module.process_summary import get_process_summary
def monitor_processes():

    processes = get_process_summary()

    for process in processes:
        print(
            f"Process ID: {process['process_id']} | "
            f"Status: {process['process_status']}"
        )
        