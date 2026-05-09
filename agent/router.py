def route_question(q: str):

    q = q.lower()

    usage_keywords = ["usage", "consume", "units"]
    file_keywords = ["file", "received", "ingestion"]
    diag_keywords = ["why", "missing", "failed", "issue"]

    if any(k in q for k in diag_keywords):
        return "DIAGNOSTICS"

    if any(k in q for k in file_keywords):
        return "FILE_STATUS"

    if any(k in q for k in usage_keywords):
        return "ACCOUNT_USAGE"

    return "UNKNOWN"