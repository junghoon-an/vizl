"""vizl: a minimal visualization library for pandas Series and DataFrames.

The public API is re-exported from :mod:`vizl.core`. Importing this package
also registers the ``.vizl`` pandas accessor (``df.vizl.line()``).
"""

from .core import PlotSpec, __version__, bar, box, hist, line, scatter
from .dashboard import Dashboard, dashboard

__all__ = [
    "line", "bar", "hist", "scatter", "box",
    "PlotSpec", "dashboard", "Dashboard", "__version__",
]
