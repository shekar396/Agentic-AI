from db.connection import get_connection

def explain_missing_usage(business_date):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT status, error_message
        FROM file_ingestion
        WHERE business_date = %s
        """,
        (business_date,)
    )
    file_row = cur.fetchone()

    cur.execute(
        """
        SELECT run_status, failure_reason
        FROM processing_run
        WHERE business_date = %s
        """,
        (business_date,)
    )
    run_row = cur.fetchone()

    cur.close()
    conn.close()

    if not file_row:
        return {"cause": "No file received"}

    if file_row[0] == "MISSING":
        return {"cause": "File missing", "details": file_row[1]}

    if run_row and run_row[0] == "FAILED":
        return {"cause": "Processing failed", "details": run_row[1]}

    return {"cause": "Usage not generated / zero usage"}