from dataclasses import dataclass


@dataclass
class ChunkItem:
    chunk_id: str
    text: str
    metadata: dict


def split_document(sections: dict[str, str], paper_meta: dict, chunk_size: int = 1200, overlap: int = 150) -> list[ChunkItem]:
    chunks: list[ChunkItem] = []
    chunk_index = 0

    for section, section_text in sections.items():
        text = section_text.strip()
        if not text:
            continue
        start = 0
        while start < len(text):
            end = min(len(text), start + chunk_size)
            chunk_text = text[start:end]
            chunk_id = f"{paper_meta.get('paper_title', 'paper')}-{chunk_index}"
            metadata = {
                "page": 1,
                "heading": section.title(),
                "chunk_id": chunk_id,
                "paper_title": paper_meta.get("paper_title", "Untitled"),
                "section": section,
                "author": paper_meta.get("author", "Not specified in the paper."),
                "year": paper_meta.get("year", "Not specified in the paper."),
            }
            chunks.append(ChunkItem(chunk_id=chunk_id, text=chunk_text, metadata=metadata))
            chunk_index += 1
            if end == len(text):
                break
            start = max(0, end - overlap)
    return chunks
