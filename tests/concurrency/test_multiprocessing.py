from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)


def execute_task():
    print("Child process is running")


if __name__ == "__main__":

    process = create_process(execute_task)

    start_process(process)

    wait_for_process(process)

    print("Process execution completed")