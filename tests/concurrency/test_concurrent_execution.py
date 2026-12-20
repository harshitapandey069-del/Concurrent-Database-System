
from os_module.concurrent_execution import run_concurrent_processes


if __name__ == "__main__":

    process_ids = [1, 2, 3, 4, 5]

    print("Starting Concurrent Execution...\n")

    run_concurrent_processes(process_ids)
