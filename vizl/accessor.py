"""Registers the ``.vizl`` accessor so charts can be called as
``df.vizl.line(...)`` or ``series.vizl.hist(...)``, matching pandas'
own ``.plot`` accessor convention.
"""

import pandas as pd

from .bar import bar
from .box import box
from .heatmap import heatmap
from .hist import hist
from .line import line
from .scatter import scatter


@pd.api.extensions.register_dataframe_accessor("vizl")
@pd.api.extensions.register_series_accessor("vizl")
class VizlAccessor:
    def __init__(self, pandas_obj):
        self._obj = pandas_obj

    def line(self, *args, **kwargs):
        return line(self._obj, *args, **kwargs)

    def bar(self, *args, **kwargs):
        return bar(self._obj, *args, **kwargs)

    def hist(self, *args, **kwargs):
        return hist(self._obj, *args, **kwargs)

    def scatter(self, *args, **kwargs):
        return scatter(self._obj, *args, **kwargs)

    def box(self, *args, **kwargs):
        return box(self._obj, *args, **kwargs)

    def heatmap(self, *args, **kwargs):
        return heatmap(self._obj, *args, **kwargs)
