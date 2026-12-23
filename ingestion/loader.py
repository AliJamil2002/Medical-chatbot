from pathlib import Path
from time import perf_counter

from langchain_community.document_loaders import (
    DirectoryLoader,
    PyPDFLoader
)

from ingestion.metadata import extract_metadata
from pypdf import PdfReader


def load_multiple_pdfs(directory: str):

    total_start = perf_counter()

    directory_path = Path(directory).resolve()

    # --------------------------------
    # 1. Validate Directory
    # --------------------------------

    if not directory_path.exists():
        raise FileNotFoundError(
            f"Directory not found: {directory}"
        )

    if not directory_path.is_dir():
        raise NotADirectoryError(
            f"Not a directory: {directory}"
        )

    # --------------------------------
    # 2. Discover PDFs
    # --------------------------------

    pdf_files = sorted(directory_path.rglob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found."
        )

    print(f"Found {len(pdf_files)} PDFs")

    # --------------------------------
    # 3. Load PDFs with Multithreading
    # --------------------------------

    text_start = perf_counter()

    loader = DirectoryLoader(
        path=str(directory_path),
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
        use_multithreading=True,
        max_concurrency=4,
        show_progress=True,
        recursive=True,
        silent_errors=False
    )

    documents = loader.load()

    text_time = perf_counter() - text_start

    # --------------------------------
    # 4. Extract Metadata
    # --------------------------------

    metadata_start = perf_counter()

    for document in documents:

        source = Path(
            document.metadata["source"]
        )

        page_number = document.metadata["page"]

        total_pages = document.metadata.get(
            "total_pages",
            None
        )

        # Get actual PDF page count
        if total_pages is None:
            try:
                

                reader = PdfReader(str(source))
                total_pages = len(reader.pages)

            except Exception:
                total_pages = None

        metadata = extract_metadata(
            str(source),
            page_number,
            total_pages
        )

        document.metadata.update(metadata)
   
    metadata_time = perf_counter() - metadata_start


    
    # --------------------------------
    # 5. Performance Summary
    # --------------------------------

    total_time = perf_counter() - total_start

    print("\n========== INGESTION SUMMARY ==========")

    print(f"PDF files:       {len(pdf_files)}")
    print(f"Documents:       {len(documents)}")

    print("\n========== PERFORMANCE ==========")

    print(f"Text Extraction: {text_time:.2f}s")
    print(f"Metadata:        {metadata_time:.2f}s")
    print(f"Total Time:      {total_time:.2f}s")

    return documents