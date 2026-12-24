"""Tests for durfmt, covering the --max-units argument-parsing fix (#5)."""
import pathlib
import subprocess
import sys

DURFMT = pathlib.Path(__file__).resolve().parent.parent / "durfmt.py"


def run(*args):
    """Run the durfmt CLI and return its stripped stdout."""
    proc = subprocess.run(
        [sys.executable, str(DURFMT), *args],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def test_max_units_zero_keeps_full_output():
    # --max-units 0 means "no limit", so output matches the flag-free run.
    assert run("--max-units", "0", "3725") == "1h 2m 5s"


def test_max_units_one_keeps_largest_unit_only():
    assert run("--max-units", "1", "3725") == "1h"


def test_output_without_flag_is_unchanged():
    assert run("3725") == "1h 2m 5s"


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as exc:
                failed += 1
                print(f"FAIL {name}: {exc}")
    sys.exit(1 if failed else 0)
