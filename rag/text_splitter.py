
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text: str) -> list[str]:
    """Split a single text string into overlapping chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    return splitter.split_text(text)


def split_pages_into_chunks(pages: list[dict]) -> list[dict]:
    """
    Split extracted PDF pages into chunks while preserving page numbers.
    Each chunk belongs to exactly one page.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    all_chunks = []
    chunk_index = 0

    for page in pages:
        page_number = page["page_number"]
        page_text = page["text"]

        page_chunks = splitter.split_text(page_text)

        for chunk in page_chunks:
            all_chunks.append({
                "chunk_index": chunk_index,
                "page_number": page_number,
                "text": chunk
            })

            chunk_index += 1

    return all_chunks
