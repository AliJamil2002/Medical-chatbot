import hashlib
import os
import re
import uuid


def normalize_text(text):
    """Normalize whitespace before duplicate detection."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def remove_duplicate_chunks(documents):

    unique_documents = []
    seen = set()

    for doc in documents:

        source = os.path.normpath(
            os.path.abspath(doc.metadata["source"])
        )

        page = doc.metadata.get("page", 0)

        content = normalize_text(doc.page_content)

        content_hash = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        # Same PDF + same page + same content
        key = (source, page, content_hash)

        if key not in seen:

            seen.add(key)

            doc.page_content = content
            doc.metadata["source"] = source

            unique_documents.append(doc)

    print("\n========== DEDUPLICATION SUMMARY ==========")
    print(f"Original chunks: {len(documents)}")
    print(f"Unique chunks: {len(unique_documents)}")
    print(f"Duplicates removed: {len(documents) - len(unique_documents)}")

    return unique_documents


def generate_chunk_id(doc):

    source = os.path.normpath(
        os.path.abspath(doc.metadata["source"])
    )

    page = doc.metadata.get("page", 0)

    content_hash = hashlib.sha256(
        doc.page_content.encode("utf-8")
    ).hexdigest()

    unique_string = f"{source}_{page}_{content_hash}"

    return str(
        uuid.uuid5(
            uuid.NAMESPACE_DNS,
            unique_string
        )
    )