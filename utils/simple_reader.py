def chunk_text(text: str, chunk_size=800, chunk_overlap=100):
    chunks = []
    start = 0
    n = len(text)
    while start < n:
        end = min(n, start + chunk_size)
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk)
        start += max(1, chunk_size - chunk_overlap)
    return chunks
