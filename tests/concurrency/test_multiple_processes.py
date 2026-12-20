from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)


def execute_task(task_id):
    print(f"Process {task_id} is running")


if __name__ == "__main__":

    processes = []

    for i in range(1, 4):
        process = create_process(execute_task, (i,))
        processes.append(process)
        start_process(process)

    for process in processes:
        wait_for_process(process)

    print("All processes completed")