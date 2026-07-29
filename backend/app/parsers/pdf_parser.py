from dataclasses import dataclass

import fitz
import pdfplumber


@dataclass
class ParsedPaper:
    text: str
    sections: dict[str, str]
    metadata: dict[str, str]


class PDFParser:
    section_candidates = [
        "abstract",
        "keywords",
        "introduction",
        "methodology",
        "experiments",
        "results",
        "discussion",
        "conclusion",
        "references",
    ]

    def extract(self, file_path: str) -> ParsedPaper:
        with fitz.open(file_path) as doc:
            pages = [page.get_text("text") for page in doc]
        full_text = "\n".join(pages)

        sections = self._split_sections(full_text)
        metadata = self._extract_metadata(file_path, full_text)
        return ParsedPaper(text=full_text, sections=sections, metadata=metadata)

    def _split_sections(self, text: str) -> dict[str, str]:
        lower = text.lower()
        sections: dict[str, str] = {}
        for idx, name in enumerate(self.section_candidates):
            start = lower.find(f"\n{name}")
            if start == -1:
                continue
            next_start = len(text)
            for next_name in self.section_candidates[idx + 1 :]:
                pos = lower.find(f"\n{next_name}", start + 1)
                if pos != -1:
                    next_start = min(next_start, pos)
            sections[name.title()] = text[start:next_start].strip()
        return sections

    def _extract_metadata(self, file_path: str, text: str) -> dict[str, str]:
        with pdfplumber.open(file_path) as pdf:
            first_page = (pdf.pages[0].extract_text() or "").splitlines()
        title = first_page[0].strip() if first_page else "Untitled"
        authors = first_page[1].strip() if len(first_page) > 1 else "Unknown"
        year = "Unknown"
        for token in text.split():
            if token.isdigit() and len(token) == 4 and token.startswith(("19", "20")):
                year = token
                break
        return {"title": title, "authors": authors, "year": year}
