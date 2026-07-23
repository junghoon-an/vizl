import matplotlib.pyplot as plt
import pandas as pd

from ._style import apply_style, color
from ._validate import require_pandas


def scatter(data, x=None, y=None, hue=None, ax=None, title=None, **kwargs):
    """Draw a scatter chart from a pandas Series or DataFrame.

    Series: plots the index against the values.
    DataFrame: requires ``x`` and ``y`` column names; ``hue`` optionally
    colors points by a grouping column.

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if ax is None:
        _, ax = plt.subplots()

    if isinstance(data, pd.Series):
        ax.scatter(data.index, data.values, color=color(0), s=40, **kwargs)
        ax.set_xlabel(data.index.name or "index")
        ax.set_ylabel(data.name or "value")
    else:
        if x is None or y is None:
            raise ValueError("scatter on a DataFrame requires both x and y column names")
        if hue is None:
            ax.scatter(data[x], data[y], color=color(0), s=40, **kwargs)
        else:
            for i, (group_key, group) in enumerate(data.groupby(hue)):
                ax.scatter(group[x], group[y], color=color(i), s=40, label=str(group_key), **kwargs)
            ax.legend(frameon=False, title=hue)
        ax.set_xlabel(x)
        ax.set_ylabel(y)

    ax.set_title(title or "")
    apply_style(ax)
    return ax
