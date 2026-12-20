from dbms_module.database import get_connection


def save_execution_log(process_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO execution_logs (process_id, message)
            VALUES (%s, %s)
        """

        cursor.execute(query, (process_id, status))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def get_execution_logs():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                log_id,
                process_id,
                message,
                log_time
            FROM execution_logs
            ORDER BY log_id DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()