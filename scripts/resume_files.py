"""Name final resume PDFs and resolve older job folders."""

import re
from datetime import date
from pathlib import Path


def _filename_part(value: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", value)
    return " ".join(cleaned.split()).strip(" .-")


def named_resume(job_dir: Path) -> Path:
    """Use the intake month so rebuilding normally keeps the same filename."""
    job_dir = Path(job_dir)
    folder_name = job_dir.resolve().name
    posting = job_dir / "job.md"
    for line in posting.read_text().splitlines() if posting.is_file() else ():
        if line.startswith("# ") and " @ " in line:
            role, company = line[2:].rsplit(" @ ", 1)
            label = f"{_filename_part(company)} - {_filename_part(role)}"
            break
    else:
        label = _filename_part(folder_name) or "Job"
    label = label.encode("utf-8")[:210].decode("utf-8", errors="ignore").rstrip(" .-")
    try:
        intake_date = date.fromisoformat(folder_name[:10])
    except ValueError:
        # Keep the month from the first build for manually named folders.
        existing = sorted(
            p for p in job_dir.iterdir()
            if p.is_file() and p.name.startswith(f"{label} - ") and p.name.endswith(" - Resume.pdf")
        ) if job_dir.is_dir() else []
        if existing:
            return existing[0]
        intake_date = date.today()
    return job_dir / f"{label} - {intake_date:%B %Y} - Resume.pdf"


def resume_for_job(job_dir: Path) -> Path:
    """Prefer the named final PDF, with support for pre-existing resume.pdf files."""
    named = named_resume(job_dir)
    legacy = named.with_name("resume.pdf")
    return legacy if not named.is_file() and legacy.is_file() else named
