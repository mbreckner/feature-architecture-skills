#!/usr/bin/env python3
"""Run workspace tests and the reused HTML validator's existing tests."""

from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    suite = unittest.TestSuite()
    for directory in (
        ROOT / "tests",
        ROOT / "skills" / "dazit-feature-architecture-html" / "scripts",
    ):
        suite.addTests(unittest.TestLoader().discover(str(directory)))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
