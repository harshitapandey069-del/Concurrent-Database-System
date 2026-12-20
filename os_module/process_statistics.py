from dbms_module.database import get_connection
def get_process_statistics():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = """
        SELECT
            process_status,
            COUNT(*) AS total
        FROM processes
        GROUP BY process_status
    """

    cursor.execute(query)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results
