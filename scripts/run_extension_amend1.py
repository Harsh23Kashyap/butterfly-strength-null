"""AMENDMENT-1.md: run the sealed scripts/run_extension.py with a u.data path override.

The sealed files read u.data and the toolkit from absolute paths on the original laptop. This wrapper changes
only where u.data is read (ML100K_U_DATA, else the shared cache two levels above the package) and puts the
toolkit at ../../toolkit on sys.path. Method, cohort, seeds, seal check and data hash check are unchanged.
Usage: python run_extension_amend1.py OUT_DIR   (OUT_DIR must not exist)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.normpath(os.path.join(PKG, "..", "..", "toolkit")))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, HERE)

import sba  # noqa: E402

DATA = os.environ.get("ML100K_U_DATA") or os.path.normpath(
    os.path.join(PKG, "..", "..", "cache", "datasets", "movielens", "ml-100k", "u.data"))

sba.DATA = DATA
sba.load_stream.__defaults__ = (DATA,)

import run_extension  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: run_extension_amend1.py OUT_DIR")
    run_extension.main(sys.argv[1])
