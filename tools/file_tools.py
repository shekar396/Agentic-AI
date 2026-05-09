# Import the helper function that creates and returns a database connection.
from db.connection import get_connection

# This function fetches file ingestion status records for a given client and date.
def get_file_status(client_name, business_date):
    # Open a connection to the database.
    conn = get_connection()
    # Create a cursor object to execute SQL queries.
    cur = conn.cursor()

    # Run a parameterized SQL query:
    # - %s placeholders are used to safely pass values (helps prevent SQL injection).
    # - We filter records by client_name and business_date.
    cur.execute(
        """
        SELECT file_name, status, received_timestamp, error_message
        FROM file_ingestion
        WHERE client_name = %s AND business_date = %s
        """,
        # Values supplied in the same order as placeholders in the SQL query.
        (client_name, business_date)
    )

    # Read all matching rows from the query result.
    rows = cur.fetchall()
    # Close cursor after use to free DB resources.
    cur.close()
    # Close database connection after use.
    conn.close()

    # If no rows are found, return a friendly message.
    if not rows:
        return {"message": "No file record found"}

    # Convert each database row (tuple) into a dictionary with readable keys.
    # r[0], r[1], etc. correspond to SELECT column order above.
    return [
        {
            # Name of the file.
            "file_name": r[0],
            # Processing status (for example: SUCCESS, FAILED, PENDING).
            "status": r[1],
            # Timestamp when file was received.
            "received_timestamp": r[2],
            # Error details if processing failed; can be None/empty otherwise.
            "error_message": r[3]
        }
        # Build one dictionary for each row returned by the query.
        for r in rows
    ]