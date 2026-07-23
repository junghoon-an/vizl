"""Core chart implementations for vizl.

Every function accepts only a pandas ``Series`` or ``DataFrame`` plus an
optional :class:`PlotSpec` bundling axis mapping and presentation options.
Charts are drawn with matplotlib using a colorblind-safe palette, and the
matplotlib ``Axes`` is returned so charts can be customized further.
Importing this module also registers the ``.vizl`` pandas accessor, e.g.
``df.vizl.line()``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

import matplotlib.pyplot as plt
import pandas as pd

__version__ = "0.1.0"

# Colorblind-safe categorical palette (fixed hue order).
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100",
           "#e87ba4", "#008300", "#4a3aa7", "#e34948"]


@dataclass
class PlotSpec:
    """Axis mapping and presentation options for a vizl chart.

    Bundling these into one object keeps every plotting function at two
    parameters (``data`` and ``spec``); matplotlib styling arguments still
    pass straight through each function's ``**kwargs``.

    Attributes:
        x: DataFrame column to use for the x-axis (``None`` uses the index).
        y: DataFrame column name or list of names for the y-series
            (``None`` auto-selects all numeric columns). Used by
            ``line``/``bar``/``scatter``.
        column: Column name or list for ``hist`` (``None`` auto-selects
            numeric columns).
        columns: Column name or list for ``box`` (``None`` auto-selects
            numeric columns).
        bins: Number of histogram bins.
        ax: Existing matplotlib ``Axes`` to draw on (``None`` creates one).
        title: Optional chart title.
    """

    x: Optional[str] = None
    y: Any = None
    column: Any = None
    columns: Any = None
    bins: int = 30
    ax: Any = None
    title: Optional[str] = None


def _check(data):
    if not isinstance(data, (pd.Series, pd.DataFrame)):
        raise TypeError(
            f"vizl only plots pandas Series/DataFrame, got {type(data).__name__}"
        )


def _columns(df, cols):
    if cols is None:
        cols = df.select_dtypes("number").columns.tolist()
        if not cols:
            raise ValueError("DataFrame has no numeric columns to plot")
    return [cols] if isinstance(cols, str) else list(cols)


def _style(ax, title):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(True, color="#e1e0d9", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors="#898781", labelcolor="#898781")
    if title:
        ax.set_title(title)
    return ax


def _axes(ax):
    return ax if ax is not None else plt.subplots()[1]


def line(data, spec=None, **kwargs):
    """Line chart: Series index-vs-values, or one line per DataFrame column."""
    _check(data)
    spec = spec or PlotSpec()
    ax = _axes(spec.ax)
    if isinstance(data, pd.Series):
        ax.plot(data.index, data.values, color=PALETTE[0], linewidth=2, **kwargs)
        ax.set_ylabel(data.name or "value")
    else:
        cols = _columns(data, spec.y)
        xv = data[spec.x] if spec.x is not None else data.index
        for i, c in enumerate(cols):
            ax.plot(xv, data[c], label=c, color=PALETTE[i % len(PALETTE)],
                    linewidth=2, **kwargs)
        ax.legend(frameon=False) if len(cols) > 1 else ax.set_ylabel(cols[0])
        if spec.x is not None:
            ax.set_xlabel(spec.x)
    return _style(ax, spec.title)


def bar(data, spec=None, **kwargs):
    """Bar chart: one bar per Series label, or grouped bars per DataFrame column."""
    _check(data)
    spec = spec or PlotSpec()
    ax = _axes(spec.ax)
    if isinstance(data, pd.Series):
        ax.bar(data.index.astype(str), data.values, color=PALETTE[0], **kwargs)
        ax.set_ylabel(data.name or "value")
    else:
        cols = _columns(data, spec.y)
        labels = (data[spec.x] if spec.x is not None else data.index).astype(str)
        n, pos = len(cols), range(len(labels))
        width = 0.8 / n
        for i, c in enumerate(cols):
            offs = [p + (i - (n - 1) / 2) * width for p in pos]
            ax.bar(offs, data[c], width=width, label=c,
                   color=PALETTE[i % len(PALETTE)], **kwargs)
        ax.set_xticks(list(pos))
        ax.set_xticklabels(labels, rotation=45 if len(labels) > 6 else 0,
                           ha="right" if len(labels) > 6 else "center")
        ax.legend(frameon=False) if n > 1 else ax.set_ylabel(cols[0])
        if spec.x is not None:
            ax.set_xlabel(spec.x)
    return _style(ax, spec.title)


def hist(data, spec=None, **kwargs):
    """Histogram: Series values, or (overlaid) DataFrame columns."""
    _check(data)
    spec = spec or PlotSpec()
    ax = _axes(spec.ax)
    if isinstance(data, pd.Series):
        ax.hist(data.dropna(), bins=spec.bins, color=PALETTE[0], edgecolor="white", **kwargs)
        ax.set_xlabel(data.name or "value")
    else:
        cols = _columns(data, spec.column)
        for i, c in enumerate(cols):
            ax.hist(data[c].dropna(), bins=spec.bins, label=c, edgecolor="white",
                    color=PALETTE[i % len(PALETTE)],
                    alpha=0.6 if len(cols) > 1 else 1.0, **kwargs)
        ax.legend(frameon=False) if len(cols) > 1 else ax.set_xlabel(cols[0])
    ax.set_ylabel("frequency")
    return _style(ax, spec.title)


def scatter(data, spec=None, **kwargs):
    """Scatter: Series index-vs-values, or DataFrame x-vs-y (both required)."""
    _check(data)
    spec = spec or PlotSpec()
    ax = _axes(spec.ax)
    if isinstance(data, pd.Series):
        ax.scatter(data.index, data.values, color=PALETTE[0], s=40, **kwargs)
        ax.set_ylabel(data.name or "value")
    else:
        if spec.x is None or spec.y is None:
            raise ValueError("scatter on a DataFrame requires both x and y")
        ax.scatter(data[spec.x], data[spec.y], color=PALETTE[0], s=40, **kwargs)
        ax.set_xlabel(spec.x)
        ax.set_ylabel(spec.y)
    return _style(ax, spec.title)


def box(data, spec=None, **kwargs):
    """Box plot: one box for a Series, or one per DataFrame column."""
    _check(data)
    spec = spec or PlotSpec()
    ax = _axes(spec.ax)
    if isinstance(data, pd.Series):
        values, labels = [data.dropna().values], [data.name or "value"]
    else:
        cols = _columns(data, spec.columns)
        values, labels = [data[c].dropna().values for c in cols], cols
    bp = ax.boxplot(values, patch_artist=True, **kwargs)
    ax.set_xticks(range(1, len(labels) + 1))
    ax.set_xticklabels(labels)
    for i, patch in enumerate(bp["boxes"]):
        patch.set_facecolor(PALETTE[i % len(PALETTE)])
        patch.set_alpha(0.7)
    return _style(ax, spec.title)


@pd.api.extensions.register_dataframe_accessor("vizl")
@pd.api.extensions.register_series_accessor("vizl")
class _VizlAccessor:
    """Enables ``df.vizl.line()`` / ``s.vizl.hist()`` style calls."""

    def __init__(self, obj):
        self._obj = obj

    line = lambda self, *a, **k: line(self._obj, *a, **k)
    bar = lambda self, *a, **k: bar(self._obj, *a, **k)
    hist = lambda self, *a, **k: hist(self._obj, *a, **k)
    scatter = lambda self, *a, **k: scatter(self._obj, *a, **k)
    box = lambda self, *a, **k: box(self._obj, *a, **k)
