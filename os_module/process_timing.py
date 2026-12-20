from dbms_module.database import get_connection
def get_process_execution_times():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = """
        SELECT
            process_id,
            TIMESTAMPDIFF(
                SECOND,
                start_time,
                completion_time
            ) AS execution_time
        FROM processes
        WHERE process_status = 'COMPLETED'
        AND start_time IS NOT NULL
        AND completion_time IS NOT NULL
        ORDER BY process_id DESC
    """

    cursor.execute(query)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results