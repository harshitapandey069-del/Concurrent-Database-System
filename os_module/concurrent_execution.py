
from multiprocessing import Process
import time


def execute_process(process_id):

    print(f"Process {process_id} started")

    time.sleep(2)

    print(f"Process {process_id} completed")


def run_concurrent_processes(process_ids):

    processes = []

    for process_id in process_ids:

        process = Process(
            target=execute_process,
            args=(process_id,)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("All processes completed")
