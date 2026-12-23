from pathlib import Path

def extract_metadata(pdf_path: str, page_number: int, total_pages: int):
 filename = Path(pdf_path).name

 metadata = {
    "source": str(pdf_path),
    "filename": filename,
    "page": page_number + 1,
    "total_pages": total_pages
}

 return metadata