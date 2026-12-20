from dbms_module.database import get_connection
def get_process_summary():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            process_id,
            transaction_id,
            process_status,
            arrival_time,
            start_time,
            completion_time
        FROM processes
        ORDER BY process_id DESC
    """

    cursor.execute(query)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results
