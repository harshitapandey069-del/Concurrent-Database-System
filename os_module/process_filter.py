from dbms_module.database import get_connection
def get_processes_by_status(status):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = """
        SELECT *
        FROM processes
        WHERE process_status = %s
        ORDER BY process_id DESC
    """

    cursor.execute(query, (status,))
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results