"""Test configuration for importing the local src package."""

from __future__ import annotations

import sys
from pathlib import Path

ROLE_ROOT = Path(__file__).resolve().parents[1]
if str(ROLE_ROOT) not in sys.path:
    sys.path.insert(0, str(ROLE_ROOT))
