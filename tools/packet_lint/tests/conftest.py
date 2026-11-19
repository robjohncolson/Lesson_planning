"""Put the packet_lint folder on sys.path and give tests helpers for real files."""
import sys
from pathlib import Path

import pytest

TOOL_DIR = Path(__file__).resolve().parent.parent
LESSON_DIR = TOOL_DIR.parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"

sys.path.insert(0, str(TOOL_DIR))


@pytest.fixture
def fixture_path():
    """Return a function that gives the path of a synthetic fixture file."""
    return lambda name: FIXTURES / name


@pytest.fixture
def real_path():
    """Return a function that gives a real lesson file path, skipping if it is missing."""
    def find(name):
        path = LESSON_DIR / name
        if not path.exists():
            pytest.skip(f"{name} is not on this machine")
        return path
    return find
