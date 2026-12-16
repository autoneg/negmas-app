"""NegMAS App - A GUI for running negotiations."""

import sys

if sys.platform == "win32":
    # Windows uses a legacy encoding for redirected output, which cannot print characters like the check mark
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8")

__version__ = "0.1.0"
