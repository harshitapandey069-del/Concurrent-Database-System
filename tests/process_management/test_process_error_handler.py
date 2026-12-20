
from os_module.process_database import create_process_record
from os_module.process_error_handler import handle_process_error


if __name__ == "__main__":

    database_process_id = create_process_record(None)

    try:
        raise ValueError("Sample process execution error")

    except Exception as error:

        result = handle_process_error(
            database_process_id,
            error
        )

        print("\nError Handling Result:")
        print(result)
