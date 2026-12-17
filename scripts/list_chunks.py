import chromadb


col = chromadb.PersistentClient(path="./chroma").get_or_create_collection("plantas")

chunks = col.get()
for chunk_id, text in zip(chunks["ids"], chunks["documents"]):
    print(f"Este é o id ->{chunk_id}:\n ========== texto inicia aqui {text}\n")