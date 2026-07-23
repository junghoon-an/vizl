import matplotlib.pyplot as plt
import pandas as pd

from ._style import apply_style, color
from ._validate import numeric_columns, require_pandas


def bar(data, x=None, y=None, ax=None, title=None, **kwargs):
    """Draw a bar chart from a pandas Series or DataFrame.

    Series: one bar per index label (handy for ``series.value_counts()``).
    DataFrame: bars for column(s) in ``y`` (all numeric columns by
    default), grouped by ``x`` if given, else keyed by the index.

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if ax is None:
        _, ax = plt.subplots()

    if isinstance(data, pd.Series):
        ax.bar(data.index.astype(str), data.values, color=color(0), **kwargs)
        ax.set_ylabel(data.name or "value")
    else:
        columns = [y] if isinstance(y, str) else list(y) if y is not None else numeric_columns(data)
        labels = data[x].astype(str) if x is not None else data.index.astype(str)
        n = len(columns)
        width = 0.8 / n
        positions = range(len(labels))
        for i, col in enumerate(columns):
            offsets = [p + (i - (n - 1) / 2) * width for p in positions]
            ax.bar(offsets, data[col], width=width, label=col, color=color(i), **kwargs)
        ax.set_xticks(list(positions))
        ax.set_xticklabels(labels, rotation=45 if len(labels) > 6 else 0, ha="right" if len(labels) > 6 else "center")
        if n > 1:
            ax.legend(frameon=False)
        else:
            ax.set_ylabel(columns[0])
        if x is not None:
            ax.set_xlabel(x)

    ax.set_title(title or "")
    apply_style(ax)
    return ax
