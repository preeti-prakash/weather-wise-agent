import re


def extract_city(user_input: str):
    # Look for city after "in" or "for"
    m = re.search(r"\b(?:in|for)\s+([A-Za-z\s\-']+)", user_input)
    if m:
        return m.group(1).strip()
    # fallback: any capitalized phrase
    m2 = re.search(r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)", user_input)
    if m2:
        return m2.group(1).strip()
    return None
