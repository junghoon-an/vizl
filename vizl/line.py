import matplotlib.pyplot as plt
import pandas as pd

from ._style import apply_style, color
from ._validate import numeric_columns, require_pandas


def line(data, x=None, y=None, ax=None, title=None, **kwargs):
    """Draw a line chart from a pandas Series or DataFrame.

    Series: the index is the x-axis, the values are the y-axis.
    DataFrame: one line per column in ``y`` (all numeric columns by
    default). ``x`` selects a column to use as the x-axis instead of the
    DataFrame's index.

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if ax is None:
        _, ax = plt.subplots()

    if isinstance(data, pd.Series):
        ax.plot(data.index, data.values, color=color(0), linewidth=2, **kwargs)
        ax.set_ylabel(data.name or "value")
    else:
        columns = [y] if isinstance(y, str) else list(y) if y is not None else numeric_columns(data)
        x_values = data[x] if x is not None else data.index
        for i, col in enumerate(columns):
            ax.plot(x_values, data[col], label=col, color=color(i), linewidth=2, **kwargs)
        if len(columns) > 1:
            ax.legend(frameon=False)
        else:
            ax.set_ylabel(columns[0])
        if x is not None:
            ax.set_xlabel(x)

    ax.set_title(title or "")
    apply_style(ax)
    return ax
