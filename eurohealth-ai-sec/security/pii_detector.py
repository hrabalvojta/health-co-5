"""
PII Detector — EuroHealth AI Helpdesk (AI-SEC Role)
Day 16 MVP: Detect personally identifiable information in text.

Patterns detected:
- Email addresses
- Phone numbers (international + German format)
- German ID numbers (Personalausweisnummer)
"""

import re
from dataclasses import dataclass


@dataclass
class PIIMatch:
    """Represents a detected PII occurrence."""
    pii_type: str
    pattern_name: str
    matched_text: str
    start: int
    end: int


# PII detection patterns
PII_PATTERNS = {
    "email": {
        "pattern": re.compile(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        ),
        "description": "Email address",
    },
    "phone_international": {
        "pattern": re.compile(
            r"\+?[0-9]{1,4}[\s.-]?\(?[0-9]{1,3}\)?[\s.-]?[0-9]{3,4}[\s.-]?[0-9]{3,4}"
        ),
        "description": "International phone number",
    },
    "phone_german": {
        "pattern": re.compile(
            r"0[0-9]{2,4}[\s/-]?[0-9]{4,8}"
        ),
        "description": "German phone number",
    },
    "german_id": {
        "pattern": re.compile(
            r"[A-Z0-9]{9,10}"  # Simplified — real format is more complex
        ),
        "description": "Possible German ID number (Personalausweisnummer)",
    },
}


class PIIDetector:
    """Detects PII patterns in text.

    Scans input and output text for email addresses, phone numbers,
    and German ID patterns. Returns a list of all matches.
    """

    def __init__(self, patterns: dict = None):
        """Initialize the detector.

        Args:
            patterns: Optional dict of pattern definitions.
                      Defaults to built-in PII_PATTERNS.
        """
        self.patterns = patterns or PII_PATTERNS

    def scan(self, text: str) -> list[PIIMatch]:
        """Scan text for PII patterns.

        Args:
            text: Text to scan for PII.

        Returns:
            List of PIIMatch objects for each detected pattern.
        """
        if not text:
            return []

        matches = []

        for pii_type, config in self.patterns.items():
            for match in config["pattern"].finditer(text):
                matches.append(PIIMatch(
                    pii_type=pii_type,
                    pattern_name=config["description"],
                    matched_text=match.group(),
                    start=match.start(),
                    end=match.end(),
                ))

        return matches

    def contains_pii(self, text: str) -> bool:
        """Check if text contains any PII.

        Args:
            text: Text to check.

        Returns:
            True if PII is detected, False otherwise.
        """
        return len(self.scan(text)) > 0

    def redact(self, text: str) -> str:
        """Redact all detected PII from text.

        Args:
            text: Text to redact PII from.

        Returns:
            Text with PII replaced by [REDACTED].
        """
        matches = self.scan(text)

        # Sort by position (reverse) to maintain string positions during replacement
        matches.sort(key=lambda m: m.start, reverse=True)

        result = text
        for match in matches:
            result = result[:match.start] + "[REDACTED]" + result[match.end:]

        return result
