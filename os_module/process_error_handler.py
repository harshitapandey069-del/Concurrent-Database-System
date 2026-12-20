
from os_module.process_database import update_process_timing
from os_module.execution_logs import save_execution_log


def handle_process_error(database_process_id, error):

    error_message = str(error)

    update_process_timing(database_process_id, "FAILED")

    save_execution_log(
        database_process_id,
        f"Process failed: {error_message}"
    )

    print(f"Process {database_process_id} Failed!")
    print(f"Error: {error_message}")

    return {
        "process_id": database_process_id,
        "status": "FAILED",
        "error": error_message
    }
