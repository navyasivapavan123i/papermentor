from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config.settings import get_settings

settings = get_settings()


class IntelligentChunker:
    def __init__(self) -> None:
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            separators=["\n## ", "\n# ", "\n\n", "\n", " ", ""],
        )

    def chunk_with_section(self, sections: dict[str, str], metadata: dict[str, str]) -> list[dict]:
        chunks: list[dict] = []
        for section, content in sections.items():
            splits = self.splitter.split_text(content)
            for idx, chunk in enumerate(splits):
                chunks.append(
                    {
                        "chunk_id": f"{section.lower().replace(' ', '_')}-{idx}",
                        "page": idx + 1,
                        "heading": section,
                        "paper_title": metadata.get("title", "Untitled"),
                        "section": section,
                        "author": metadata.get("authors", "Unknown"),
                        "year": metadata.get("year", "Unknown"),
                        "content": chunk,
                    }
                )
        return chunks
