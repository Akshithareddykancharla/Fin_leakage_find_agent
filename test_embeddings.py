from fastembed import TextEmbedding

model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)

text = "Early termination fee per line"

embeddings = list(model.embed([text]))

vector = embeddings[0]

print("Original text:", text)
print("Embedding dimensions:", len(vector))
print("First 10 values:", vector[:10])