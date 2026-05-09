from db.connection import get_connection

def get_account_usage(account_id, business_date):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT units_consumed, source_file
        FROM account_usage
        WHERE account_id = %s AND business_date = %s
        """,
        (account_id, business_date)
    )

    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        return {"message": "No usage data found"}

    return {
        "account_id": account_id,
        "business_date": business_date,
        "units_consumed": row[0],
        "source_file": row[1]
    }