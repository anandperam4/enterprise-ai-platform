def format_knowledge(
    documents: list[dict]
) -> list[dict]:

    results = []

    for document in documents[:5]:

        results.append(
            {
                "source": document.get(
                    "source"
                ),

                "content": document.get(
                    "content"
                ),
            }
        )

    return results

# The important part is:
# documents[:5]


# Don't inject 50 documents into every request.
# Later your flow should be:
# Current Request
#       ↓
# pgvector search
#       ↓
# Top relevant chunks
#       ↓
# Context Builder