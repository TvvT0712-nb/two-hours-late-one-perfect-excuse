"""Format tests: gate (1-180 UTF-8 chars), word cap, scenario anchors."""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
            check=True, env=env, timeout=30,
        )
        with open(out, "rb") as fh:
            raw = fh.read()
    return raw.decode("utf-8")  # raises if not valid UTF-8


def test_gate_and_word_cap() -> None:
    text = run_entry().strip()
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "not only white space"
    assert len(text.split()) < 25, len(text.split())  # under 25, strictest reading
    assert "\n" not in text, "one text message, one line"


def test_scenario_anchors() -> None:
    text = run_entry().strip().lower()
    assert "sorry" in text
    assert "woke up" in text and "two hours late" in text
    assert "on my way now" in text
    # No stock alarm/traffic excuse: originality criterion.
    assert "alarm" not in text and "traffic" not in text


if __name__ == "__main__":
    test_gate_and_word_cap()
    test_scenario_anchors()
    print("all format tests passed")
