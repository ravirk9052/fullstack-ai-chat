
from retrieval_service import retrieve_relevant_chunks

question = "What is React used for?"

results = retrieve_relevant_chunks(question)

print("User Question:", question)

for index, result in enumerate(results, start=1):

    print(f"\n--- Result {index} ---")
    print("Content:", result["content"])
    print("Metadata:", result["metadata"])
