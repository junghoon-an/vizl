"""vizl: a lightweight visualization library for pandas Series and DataFrames.

vizl draws charts directly from pandas objects using matplotlib as its
rendering backend. Every chart function validates that its input is a
pandas Series or DataFrame, applies a colorblind-safe default palette,
and returns the matplotlib Axes it drew on so charts can be composed and
customized further.

Charts are also available as a pandas accessor, e.g. ``df.vizl.line()``
or ``series.vizl.hist()``.
"""

from .bar import bar
from .box import box
from .heatmap import heatmap
from .hist import hist
from .line import line
from .scatter import scatter
from . import accessor  # noqa: F401  (registers the .vizl accessor on import)

__version__ = "0.1.0"

__all__ = [
    "line",
    "bar",
    "hist",
    "scatter",
    "box",
    "heatmap",
    "__version__",
]
