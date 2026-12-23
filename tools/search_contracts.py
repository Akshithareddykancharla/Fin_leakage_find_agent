from qdrant_client import QdrantClient, models
from fastembed import TextEmbedding


client = QdrantClient(path="qdrant_data")

model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


def search(query, carrier=None):

    query_vector = list(model.query_embed(query))[0]

    carrier_filter = None

    if carrier:
        carrier_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="carrier",
                    match=models.MatchValue(value=carrier)
                )
            ]
        )

    results = client.query_points(
        collection_name="contracts",
        query=query_vector.tolist(),
        query_filter=carrier_filter,
        limit=3,
        with_payload=True
    ).points

    return results


if __name__ == "__main__":

    results = search(
        "early termination fee per line",
        carrier="Nimbus"
    )

    for result in results:

        data = result.payload

        print("\nCarrier:", data["carrier"])
        print("Section:", data["section_number"])
        print("Title:", data["section_title"])
        print("Pages:", data["page_start"], "-", data["page_end"])
        print("Similarity Score:", round(result.score, 4))
        print("Text:", data["text"])
        print("-" * 50)

    client.close()