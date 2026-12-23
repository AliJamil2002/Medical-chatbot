from collections import Counter


def check_duplicate_chunks(chunks):

    chunk_texts = [
        " ".join(doc.page_content.split())
        for doc in chunks
    ]

    counts = Counter(chunk_texts)

    duplicates = {
        text: count
        for text, count in counts.items()
        if count > 1
    }

    total_duplicates = sum(
        count - 1 for count in duplicates.values()
    )

    print("\n========== CHUNK DUPLICATION ==========")

    print("Total chunks:", len(chunks))
    print("Unique chunks:", len(counts))
    print("Duplicate chunks:", total_duplicates)

    for text, count in list(duplicates.items())[:5]:

        print("\nDuplicate count:", count)
        print("Content:", text[:200])