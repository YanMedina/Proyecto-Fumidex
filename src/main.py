import sys
from pathlib import Path

# Add the project folder so imports beginning with `src.` work when VS Code
# runs this file directly, as well as when launched with `python -m src.main`.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.gui_main import main


import utils.transport
import utils.session
if __name__ == '__main__':
    raise SystemExit(main())
