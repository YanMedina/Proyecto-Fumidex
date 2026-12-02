import sys
from pathlib import Path

# Permite ejecutar este archivo directamente o mediante `python -m src.main`.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.gui_main import main


import utils.transport
import utils.session
if __name__ == '__main__':
    raise SystemExit(main())