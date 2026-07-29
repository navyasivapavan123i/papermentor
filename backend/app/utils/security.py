import os
import re
from pathlib import Path


SAFE_FILENAME_RE = re.compile(r"[^a-zA-Z0-9_.-]+")


def sanitize_filename(filename: str) -> str:
    sanitized = SAFE_FILENAME_RE.sub("_", filename).strip("._")
    return sanitized or "paper.pdf"


def validate_pdf_filename(filename: str) -> bool:
    return Path(filename).suffix.lower() == ".pdf"


def validate_upload_size(size_bytes: int, max_mb: int) -> bool:
    return size_bytes <= max_mb * 1024 * 1024


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)
