all_chunks = []

def store_chunks(chunks: list[str]):
    global all_chunks
    all_chunks = chunks

def get_chunks() -> list[str]:
    return all_chunks