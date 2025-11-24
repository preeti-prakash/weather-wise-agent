import re
from typing import Optional


def extract_city(user_input: str) -> Optional[str]:
    """Extract city name from user input"""
    if not user_input:
        return None

    m = re.search(
        r"\b(?:in|for)\s+([A-Za-z][A-Za-z\s\-\']+)", user_input, re.IGNORECASE)
    if m:
        return m.group(1).strip()

    if 1 <= len(user_input.strip().split()) <= 4:
        return user_input.strip()

    return None
