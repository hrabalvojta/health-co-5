"""Data-quality validation utilities for Week 5 Day 17 AI-SE deliverable."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import re
from pathlib import Path


EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}")
PHONE_REGEX = re.compile(r"\\+?\\d[\\d\\s().-]{7,}")
CZECH_ID_REGEX = re.compile(r"\\d{2}[01-5]\\d[0-3]\\d/?\\d{3,4}")
ISO_DATE_REGEX = re.compile(r"(20\\d{2}-\\d{2}-\\d{2})")
HTML_META_DATE_REGEX = re.compile(
    r'<meta[^>]*?(?:name|property)=["\'](?:last-modified|last_modified)["\'][^>]*?content=["\']([^"\']+)["\']',
    re.IGNORECASE,
)


@dataclass
class PageQualityResult:
    """Validation result for a single page."""

    page_id: str
    checks: dict[str, str]
    source_path: str
    timestamp: str


class DataQualityValidator:
    """Runs staleness, duplicate, language, and PII checks before indexing."""

    def __init__(self, stale_days_threshold: int = 180, expected_language: str = "en") -> None:
        self.stale_days_threshold = stale_days_threshold
        self.expected_language = expected_language
        self._seen_hashes: dict[str, str] = {}

    def validate_page(
        self,
        page_id: str,
        raw_content: str,
        source_path: Path,
        file_timestamp: datetime,
    ) -> PageQualityResult:
        """Validate one page and return a deterministic result payload."""
        normalized = normalize_whitespace(strip_html(raw_content))
        checks: dict[str, str] = {}

        checks["staleness"] = self._staleness_status(raw_content, file_timestamp)
        checks["duplicate"] = self._duplicate_status(page_id, normalized)
        checks["language"] = self._language_status(normalized)
        checks["pii"] = self._pii_status(normalized)

        return PageQualityResult(
            page_id=page_id,
            checks=checks,
            source_path=str(source_path),
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

    def should_index(self, result: PageQualityResult) -> bool:
        """Block indexing for hard-fail checks and allow warnings."""
        hard_failures = {
            "staleness",
            "duplicate",
            "language",
        }
        for key in hard_failures:
            if result.checks.get(key, "").startswith("FAIL"):
                return False
        return True

    def redact_pii(self, text: str) -> str:
        """Redact common PII patterns before storing text."""
        text = EMAIL_REGEX.sub("[EMAIL]", text)
        text = PHONE_REGEX.sub("[PHONE]", text)
        text = CZECH_ID_REGEX.sub("[CZ_ID]", text)
        return text

    def _staleness_status(self, raw_content: str, file_timestamp: datetime) -> str:
        extracted_date = extract_last_modified(raw_content)
        if extracted_date is None:
            extracted_date = file_timestamp.date().isoformat()

        try:
            parsed_date = datetime.fromisoformat(extracted_date)
        except ValueError:
            return "WARN:INVALID_DATE"

        age_days = (datetime.now(timezone.utc) - parsed_date.replace(tzinfo=timezone.utc)).days
        if age_days > self.stale_days_threshold:
            return f"FAIL:STALE_{age_days}d"
        return f"PASS:{age_days}d"

    def _duplicate_status(self, page_id: str, normalized_text: str) -> str:
        digest = hashlib.sha256(normalized_text.encode("utf-8")).hexdigest()
        if digest in self._seen_hashes:
            return f"FAIL:DUPLICATE_OF:{self._seen_hashes[digest]}"

        self._seen_hashes[digest] = page_id
        return "PASS"

    def _language_status(self, normalized_text: str) -> str:
        detected_language = detect_language(normalized_text)
        if detected_language != self.expected_language:
            return f"FAIL:{detected_language}"
        return "PASS:en"

    def _pii_status(self, normalized_text: str) -> str:
        email_matches = len(EMAIL_REGEX.findall(normalized_text))
        phone_matches = len(PHONE_REGEX.findall(normalized_text))
        czech_id_matches = len(CZECH_ID_REGEX.findall(normalized_text))
        total_matches = email_matches + phone_matches + czech_id_matches
        if total_matches == 0:
            return "PASS"

        return (
            "WARN:"
            f"emails={email_matches};phones={phone_matches};cz_ids={czech_id_matches}"
        )


def strip_html(text: str) -> str:
    """Remove html tags and collapse entities for dirty Confluence exports."""
    without_scripts = re.sub(r"<script.*?</script>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    without_styles = re.sub(r"<style.*?</style>", " ", without_scripts, flags=re.IGNORECASE | re.DOTALL)
    without_tags = re.sub(r"<[^>]+>", " ", without_styles)
    return without_tags.replace("&nbsp;", " ").replace("&amp;", "&")


def normalize_whitespace(text: str) -> str:
    """Compact whitespace while preserving readable spaces."""
    return re.sub(r"\s+", " ", text).strip()


def extract_last_modified(raw_content: str) -> str | None:
    """Extract last-modified from markdown front matter or html metadata."""
    frontmatter_match = re.search(r"last_modified\s*:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", raw_content)
    if frontmatter_match:
        return frontmatter_match.group(1)

    meta_match = HTML_META_DATE_REGEX.search(raw_content)
    if meta_match:
        candidate = meta_match.group(1)
        date_match = ISO_DATE_REGEX.search(candidate)
        return date_match.group(1) if date_match else None

    date_match = ISO_DATE_REGEX.search(raw_content)
    return date_match.group(1) if date_match else None


def detect_language(text: str) -> str:
    """Heuristic language detector for EN/DE/CZ educational corpus."""
    sample = text.lower()[:1000]

    english_markers = ["the", "and", "password", "vpn", "reset", "employee"]
    german_markers = ["und", "ist", "passwort", "zuruck", "hilfe", "mitarbeiter"]
    czech_markers = ["a", "heslo", "vpn", "zamestnanec", "podpora", "jak"]

    scores = {
        "en": sum(marker in sample for marker in english_markers),
        "de": sum(marker in sample for marker in german_markers),
        "cs": sum(marker in sample for marker in czech_markers),
    }

    best_language = max(scores, key=scores.get)
    if scores[best_language] == 0:
        return "unknown"
    return best_language
