def create_chunks(text: str,chunk_size: int = 500,chunk_overlap: int = 100):
    text = text.strip()
    if not text:
        return []
    
    chunks = []# Initialize an empty list to hold the chunks
    start = 0 # Initialize the start position

    text_length = len(text)

    while start < text_length: # Loop until the start position reaches the end of the text
        end = start + chunk_size
        chunk = text[start:end].strip()# Extract the chunk and remove leading/trailing whitespace
        
        if chunk:
            chunks.append(chunk)# Add the chunk to the list if it's not empty
        start += (chunk_size - chunk_overlap)# Move the start position forward by the chunk size minus the overlap

    return chunks
