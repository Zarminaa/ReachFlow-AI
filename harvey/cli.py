"""The old ``harvey`` command: says it moved, then runs ``reachflow``."""

import sys
from pathlib import Path

from harvey import NOTICE


def _find_reachflow():
    """An editable install made before the rename only maps the ``harvey``
    package, so after a plain ``git pull`` Python can't see ``reachflow``
    until ``pip install -e .`` runs again. It sits next to this package in
    the same checkout, so point Python at the checkout."""
    try:
        import reachflow  # noqa: F401
    except ModuleNotFoundError:
        checkout = Path(__file__).resolve().parent.parent
        if (checkout / "reachflow" / "__init__.py").is_file():
            sys.path.insert(0, str(checkout))


def main():
    print(NOTICE, file=sys.stderr)
    _find_reachflow()
    from reachflow.cli import main as reachflow_main
    sys.argv[0] = "reachflow"
    return reachflow_main()
