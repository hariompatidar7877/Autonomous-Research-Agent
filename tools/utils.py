def clean_text(text: str):

    return text.strip().replace("\n", " ")


def truncate_text(text: str, limit=500):

    if len(text) <= limit:
        return text

    return text[:limit] + "..."