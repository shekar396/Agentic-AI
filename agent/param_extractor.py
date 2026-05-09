import re
import dateparser


def extract_date(text: str):
    """
    Extracts date from natural language or ISO formats.
    Supports:
    - 2026-05-04
    - May 4th
    - may o4th (OCR-like noise)
    - yesterday
    - last friday
    """

    # Clean noisy characters (important for "o4th" type issues)
    cleaned_text = re.sub(r"o(\d)", r"\1", text.lower())  # o4th → 4th

    dt = dateparser.parse(cleaned_text)

    if dt:
        return dt.strftime("%Y-%m-%d")

    return None


def extract_account(text: str):
    """
    Extracts account IDs like:
    - account101
    - Account202
    """

    match = re.search(r"(account\s*\d+)", text.lower())

    if match:
        # normalize spacing: "account 101" → "Account101"
        return match.group().replace(" ", "").capitalize()

    return None