"""Tests for the startup pitch entry."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "main.py"

EXPECTED = (
    "We charge $12 a month to cancel the subscriptions you forgot, "
    "and we bury our own cancel button because 40% of you forgetting us is the margin."
)


def run_entry(tmp_path: Path) -> str:
    out = tmp_path / "entry.txt"
    env = dict(os.environ)
    env["ENTRY_OUTPUT"] = str(out)
    result = subprocess.run(
        [sys.executable, str(MAIN)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert out.exists(), "entry file was not created"
    return out.read_text(encoding="utf-8")


def test_pitch_length(tmp_path):
    text = run_entry(tmp_path)
    assert 1 <= len(text) <= 160, f"length {len(text)} out of range 1-160"


def test_pitch_single_sentence(tmp_path):
    text = run_entry(tmp_path).strip()
    # One sentence: exactly one terminal period at the end, no internal sentence breaks.
    assert text.endswith("."), "pitch must end with a period"
    body = text[:-1]
    assert "." not in body, "pitch must be a single sentence"
    assert "!" not in text and "?" not in text, "pitch must be a single declarative sentence"


def test_pitch_non_whitespace(tmp_path):
    text = run_entry(tmp_path)
    assert text.strip(), "pitch must not be empty or whitespace only"


def test_pitch_exact_text(tmp_path):
    text = run_entry(tmp_path)
    assert text == EXPECTED
