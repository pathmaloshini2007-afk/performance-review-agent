import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection("reviews")

collection.add(
    documents=[
        "Good communication improves team success",
        "Time management is important for productivity",
        "Teamwork leads to better outcomes"
    ],
    ids=["1", "2", "3"]
)

def get_context(query):
    results = collection.query(query_texts=[query], n_results=1)
    return results['documents'][0][0] 