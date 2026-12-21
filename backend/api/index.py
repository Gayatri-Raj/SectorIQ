"""Vercel ASGI entry point for the SectorIQ FastAPI backend."""
import sys
from pathlib import Path

# The API lives in /backend while the shared agent, analysis, tools,
# RAG and report packages live at the repository root.
REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from backend.main import app  # noqa: E402

