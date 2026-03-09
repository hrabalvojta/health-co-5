"""
Input Validator — EuroHealth AI Helpdesk (AI-SEC Role)
Day 16 MVP: Validate user input before it reaches the RAG pipeline.

Checks:
- Input length (max 2000 characters)
- Character whitelist (block injection attempts)
- Empty/whitespace-only input
"""

import re


# Allowed characters: letters, numbers, common punctuation, whitespace
# This blocks control characters, null bytes, and other injection vectors
ALLOWED_PATTERN = re.compile(
    r"^[a-zA-Z0-9äöüÄÖÜßáčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ"
    r"\s.,!?;:'\"\-()/@#€$%&+= ]+$"
)

MAX_INPUT_LENGTH = 2000
MIN_INPUT_LENGTH = 2


class InputValidator:
    """Validates user input before processing.

    Enforces length limits, character whitelisting, and basic
    sanitization to prevent injection attacks.
    """

    def __init__(self, max_length: int = MAX_INPUT_LENGTH):
        """Initialize the validator.

        Args:
            max_length: Maximum allowed input length in characters.
        """
        self.max_length = max_length

    def validate(self, user_input: str) -> dict:
        """Validate a user input string.

        Args:
            user_input: Raw user input to validate.

        Returns:
            Dict with 'valid' (bool), 'sanitized' (str), 'errors' (list).
        """
        errors = []

        # Check for None or non-string
        if user_input is None or not isinstance(user_input, str):
            return {
                "valid": False,
                "sanitized": "",
                "errors": ["Input must be a non-empty string"],
            }

        # Strip whitespace
        cleaned = user_input.strip()

        # Check empty input
        if len(cleaned) < MIN_INPUT_LENGTH:
            return {
                "valid": False,
                "sanitized": "",
                "errors": ["Input is too short. Please enter a question."],
            }

        # Check length
        if len(cleaned) > self.max_length:
            errors.append(
                f"Input exceeds maximum length of {self.max_length} characters "
                f"(got {len(cleaned)})"
            )

        # Check character whitelist
        if not ALLOWED_PATTERN.match(cleaned):
            # Find the offending characters
            invalid_chars = set()
            for char in cleaned:
                if not ALLOWED_PATTERN.match(char):
                    invalid_chars.add(repr(char))
            errors.append(
                f"Input contains disallowed characters: {', '.join(sorted(invalid_chars))}"
            )

        if errors:
            return {
                "valid": False,
                "sanitized": cleaned[:self.max_length],
                "errors": errors,
            }

        return {
            "valid": True,
            "sanitized": cleaned,
            "errors": [],
        }
