def clean_text(text: str) -> str:
    """
    Cleans extracted website text by removing extra spaces,
    newlines, and tabs.
    """
    text = text.replace("\n", " ")
    text = text.replace("\t", " ")
    text = " ".join(text.split())
    return text


def create_chunks(
    text: str, url: str, title: str, chunk_size: int = 500, chunk_overlap: int = 100
):
    """
    Splits text into overlapping chunks and attaches metadata.
    """
    documents = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk_text = text[start:end]

        documents.append(
            {"text": chunk_text, "metadata": {"source": url, "title": title}}
        )

        start = end - chunk_overlap
        if start < 0:
            start = 0

    return documents

