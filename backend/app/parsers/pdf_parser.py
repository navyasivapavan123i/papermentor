from dataclasses import dataclass
from pathlib import Path
import re


@dataclass
class ParsedPaper:
    title: str
    authors: str
    year: str
    full_text: str
    sections: dict[str, str]


SECTION_HEADINGS = [
    "abstract",
    "introduction",
    "methodology",
    "experiments",
    "results",
    "discussion",
    "conclusion",
    "references",
]


def _extract_with_pymupdf(file_path: Path) -> str:
    import fitz  # type: ignore

    text_parts: list[str] = []
    with fitz.open(file_path) as doc:
        for page in doc:
            text_parts.append(page.get_text("text"))
    return "\n".join(text_parts)


def _extract_with_pdfplumber(file_path: Path) -> str:
    import pdfplumber  # type: ignore

    text_parts: list[str] = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)


def _extract_fallback(file_path: Path) -> str:
    raw = file_path.read_bytes().decode("latin-1", errors="ignore")
    snippets = re.findall(r"\(([^\)]{8,500})\)", raw)
    return "\n".join(snippets)


def extract_text(file_path: Path) -> str:
    for extractor in (_extract_with_pymupdf, _extract_with_pdfplumber, _extract_fallback):
        try:
            text = extractor(file_path)
            if text.strip():
                return text
        except Exception:
            continue
    return ""


def detect_sections(text: str) -> dict[str, str]:
    normalized = text.replace("\r", "")
    positions: list[tuple[int, str]] = []
    for heading in SECTION_HEADINGS:
        match = re.search(rf"(?im)^\s*{re.escape(heading)}\s*$", normalized)
        if match:
            positions.append((match.start(), heading))
    positions.sort()

    if not positions:
        return {"full_text": normalized}

    sections: dict[str, str] = {}
    for index, (start, name) in enumerate(positions):
        end = positions[index + 1][0] if index + 1 < len(positions) else len(normalized)
        sections[name] = normalized[start:end].strip()
    return sections


def parse_paper(file_path: Path) -> ParsedPaper:
    text = extract_text(file_path)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    title = lines[0][:250] if lines else "Untitled"
    authors = lines[1][:250] if len(lines) > 1 else "Not specified in the paper."
    year_match = re.search(r"(19|20)\d{2}", text)
    year = year_match.group(0) if year_match else "Not specified in the paper."

    return ParsedPaper(
        title=title,
        authors=authors,
        year=year,
        full_text=text,
        sections=detect_sections(text),
    )
