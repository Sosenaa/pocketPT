"""Stage 6E.1 offline-only strategy interface, not production registration."""
from pathlib import Path
import sys
_root=Path(__file__).resolve().parents[2]
if str(_root/'backend') not in sys.path:sys.path.insert(0,str(_root/'backend'))
