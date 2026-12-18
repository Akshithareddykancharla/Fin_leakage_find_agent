from pathlib import Path
from qdrant_client import QdrantClient, models
from fastembed import TextEmbedding
from chunk_contracts import chunk_contract


# Step 1: Connect to local Qdrant
client = QdrantClient(path="qdrant_data")

collection_name = "contracts"


# Step 2: Create a collection if it doesn't exist
if not client.collection_exists(collection_name):

    client.create_collection(
        collection_name=collection_name,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )


# Step 3: Load the embedding model
model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


# Step 4: Read all four contracts
all_chunks = []

for pdf_file in Path("data").glob("*.pdf"):

    chunks = chunk_contract(pdf_file)

    all_chunks.extend(chunks)

print("Total chunks:", len(all_chunks))


# Step 5: Generate embeddings
texts = [chunk["text"] for chunk in all_chunks]

embeddings = list(model.embed(texts))


# Step 6: Prepare Qdrant records
points = []

for chunk, vector in zip(all_chunks, embeddings):

    point = models.PointStruct(
        id=chunk["point_id"],
        vector=vector.tolist(),
        payload=chunk
    )

    points.append(point)


# Step 7: Store the records
client.upsert(
    collection_name=collection_name,
    points=points,
    wait=True
)


# Step 8: Verify the number of records
count = client.count(
    collection_name=collection_name,
    exact=True
).count

print("Records stored in Qdrant:", count)

client.close()