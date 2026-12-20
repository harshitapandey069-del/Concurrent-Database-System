from dbms_module.database import get_connection


def create_process_record(transaction_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO processes (transaction_id, process_status)
            VALUES (%s, 'READY')
        """

        cursor.execute(query, (transaction_id,))
        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_process_status(process_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE processes
            SET process_status = %s
            WHERE process_id = %s
        """

        cursor.execute(query, (status, process_id))
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_process_timing(process_id, status):

    if status not in ("RUNNING", "COMPLETED", "FAILED"):
        raise ValueError("Invalid process status")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        if status == "RUNNING":
            query = """
                UPDATE processes
                SET process_status = %s,
                    start_time = CURRENT_TIMESTAMP
                WHERE process_id = %s
            """
        else:
            query = """
                UPDATE processes
                SET process_status = %s,
                    completion_time = CURRENT_TIMESTAMP
                WHERE process_id = %s
            """

        cursor.execute(query, (status, process_id))
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def update_process_transaction_id(process_id, transaction_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            UPDATE processes
            SET transaction_id = %s
            WHERE process_id = %s
        """

        cursor.execute(query, (transaction_id, process_id))
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()