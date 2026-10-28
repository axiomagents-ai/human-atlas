"""Exact palate GLB on stdout; --verify delegates the complete logical-payload check."""
from pathlib import Path
import runpy
R=Path(__file__).resolve().parents[1]
runpy.run_path(str(R/'docs/source-archive/palate-candidates/read_payload.py'),run_name='__main__')
