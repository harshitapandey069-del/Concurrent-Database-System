from os_module.process_database import (
    create_process_record,
    update_process_timing
)

from os_module.execution_logs import save_execution_log


if __name__ == "__main__":

    try:
        process_id = create_process_record(1)

        save_execution_log(process_id, "Process created")

        update_process_timing(process_id, "RUNNING")

        save_execution_log(process_id, "Process running")

        update_process_timing(process_id, "COMPLETED")

        save_execution_log(process_id, "Process completed")

        print("Process executed successfully")
        print("Process ID:", process_id)

    except Exception as e:
        print("Error:", e)