from langchain_huggingface import HuggingFaceEmbeddings

# 1. Initialize the model
# This will download the model (~90MB) on the first run
model_name = "sentence-transformers/all-MiniLM-L6-v2"
model_kwargs = {'device': 'cpu'}  # Change to 'cuda' if you have an NVIDIA GPU
encode_kwargs = {'normalize_embeddings': False}

hf_embeddings = HuggingFaceEmbeddings(
    model_name=model_name,
    model_kwargs=model_kwargs,
    encode_kwargs=encode_kwargs
)

# 2. Embed a single query
query = "What is the capital of India?"
query_vector = hf_embeddings.embed_query(query)

print(f"Vector length: {len(query_vector)}")
print(f"First 5 values: {query_vector[:5]}")

# 3. Embed multiple documents (for a Vector Database)
documents = ["New Delhi is the capital.", "Mumbai is the financial hub."]
doc_vectors = hf_embeddings.embed_documents(documents)
print(f"Successfully embedded {len(doc_vectors)} documents.")