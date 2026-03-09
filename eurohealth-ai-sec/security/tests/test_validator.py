"""
Tests for Input Validator and PII Detector — EuroHealth AI Helpdesk (AI-SEC Role)
Day 16 MVP: Basic tests covering happy path, edge cases, and failure modes.

Run: python -m pytest tests/ -v
"""

import sys
from pathlib import Path

# Add parent directory to path so we can import security modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from validator import InputValidator
from pii_detector import PIIDetector


class TestInputValidator:
    """Tests for the InputValidator class."""

    def setup_method(self):
        """Create a fresh validator for each test."""
        self.validator = InputValidator()

    # ── Happy Path ──

    def test_valid_simple_query(self):
        """Normal IT support question should pass validation."""
        result = self.validator.validate("How do I reset my VPN password?")
        assert result["valid"] is True
        assert result["errors"] == []

    def test_valid_german_characters(self):
        """German text with umlauts should pass."""
        result = self.validator.validate("Wie ändere ich mein Passwort für das VPN?")
        assert result["valid"] is True

    def test_valid_czech_characters(self):
        """Czech text with diacritics should pass."""
        result = self.validator.validate("Jak změním heslo pro VPN připojení?")
        assert result["valid"] is True

    # ── Edge Cases ──

    def test_empty_input(self):
        """Empty string should fail validation."""
        result = self.validator.validate("")
        assert result["valid"] is False
        assert len(result["errors"]) > 0

    def test_whitespace_only(self):
        """Whitespace-only input should fail validation."""
        result = self.validator.validate("   \t  \n  ")
        assert result["valid"] is False

    def test_none_input(self):
        """None input should fail validation gracefully."""
        result = self.validator.validate(None)
        assert result["valid"] is False

    def test_single_character(self):
        """Single character is too short."""
        result = self.validator.validate("a")
        assert result["valid"] is False

    # ── Failure Modes ──

    def test_too_long_input(self):
        """Input exceeding max length should fail."""
        long_input = "a" * 2001
        result = self.validator.validate(long_input)
        assert result["valid"] is False
        assert any("maximum length" in e for e in result["errors"])

    def test_max_length_exact(self):
        """Input at exactly max length should pass."""
        exact_input = "a" * 2000
        result = self.validator.validate(exact_input)
        assert result["valid"] is True


class TestPIIDetector:
    """Tests for the PIIDetector class."""

    def setup_method(self):
        """Create a fresh detector for each test."""
        self.detector = PIIDetector()

    # ── Happy Path: PII Detection ──

    def test_detect_email(self):
        """Email addresses should be detected."""
        text = "Contact john.smith@example.com for help."
        matches = self.detector.scan(text)
        assert len(matches) >= 1
        assert any(m.pii_type == "email" for m in matches)

    def test_detect_phone(self):
        """Phone numbers should be detected."""
        text = "Call me at +49 69 123 4567."
        matches = self.detector.scan(text)
        assert len(matches) >= 1

    def test_no_pii_in_clean_text(self):
        """Clean IT support text should have no PII."""
        text = "How do I install VS Code on my laptop?"
        assert self.detector.contains_pii(text) is False

    # ── Redaction ──

    def test_redact_email(self):
        """Emails should be replaced with [REDACTED]."""
        text = "Send to john@example.com please."
        result = self.detector.redact(text)
        assert "john@example.com" not in result
        assert "[REDACTED]" in result

    def test_redact_preserves_clean_text(self):
        """Text without PII should remain unchanged."""
        text = "How do I reset my password?"
        result = self.detector.redact(text)
        assert result == text

    # ── Edge Cases ──

    def test_empty_text(self):
        """Empty text should return no matches."""
        matches = self.detector.scan("")
        assert matches == []

    def test_eurohealth_email_still_detected(self):
        """Even internal emails should be detected as PII."""
        text = "Email anna.mueller@eurohealth.eu for updates."
        assert self.detector.contains_pii(text) is True
