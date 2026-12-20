from os_module.process_manager import (
    create_process,
    start_process,
    wait_for_process
)

from os_module.process_database import (
    create_process_record,
    update_process_timing
)

from os_module.execution_logs import save_execution_log


def execute_task(process_id):

    try:
        update_process_timing(process_id, "RUNNING")
        save_execution_log(process_id, "Process running")

        print("Child process is executing")

        update_process_timing(process_id, "COMPLETED")
        save_execution_log(process_id, "Process completed")

    except Exception as e:
        update_process_timing(process_id, "FAILED")
        save_execution_log(process_id, str(e))
        raise


if __name__ == "__main__":

    process_id = create_process_record(1)

    process = create_process(execute_task, (process_id,))

    start_process(process)
    wait_for_process(process)

    if process.exitcode == 0:
        print("Process completed successfully")
    else:
        print("Process failed")