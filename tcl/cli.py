"""Argument checks shared by the command-line scripts.

In a notebook, `!python x.py --out "{RES}"` is passed on literally when any `{name}` on that line is undefined (for
example after a runtime restart without re-running the first cells). Without this check the scripts would then
quietly write to a folder literally called `{RES}` on the local disk, or score nothing.
"""

import os
import re

_PLACEHOLDER = re.compile(r"\{[A-Za-z_][A-Za-z0-9_]*\}")


def check_args(a, results=None):
    """Stop with a clear message if a path argument still holds a notebook `{NAME}` placeholder, or if the
    results folder (when given) does not exist."""
    bad = []
    for k, v in vars(a).items():
        for s in (v if isinstance(v, (list, tuple)) else [v]):
            if isinstance(s, str) and _PLACEHOLDER.search(s) and k != "models":
                bad.append(f"--{k} {s}")
    if bad:
        raise SystemExit("unexpanded notebook variable(s): " + ", ".join(bad) + "\n-> the notebook variables are not "
                         "defined in this session (runtime restarted?). Run cells 1, 2 and 6 again, then this cell.")
    if results is not None and not os.path.isdir(results):
        raise SystemExit(f"results folder not found: {results}")
