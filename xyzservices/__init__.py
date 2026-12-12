from .lib import Bunch, TileProvider, load_json  # noqa
from .providers import providers  # noqa

from importlib.metadata import version, PackageNotFoundError
import contextlib

with contextlib.suppress(PackageNotFoundError):
    __version__ = version("xyzservices")
