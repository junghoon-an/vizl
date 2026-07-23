import matplotlib.pyplot as plt
import pandas as pd

from ._style import apply_style, color
from ._validate import numeric_columns, require_pandas


def hist(data, column=None, bins=30, ax=None, title=None, **kwargs):
    """Draw a histogram from a pandas Series or DataFrame.

    Series: a histogram of its values.
    DataFrame: a histogram of ``column`` (all numeric columns by default,
    overlaid with transparency when there is more than one).

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if ax is None:
        _, ax = plt.subplots()

    if isinstance(data, pd.Series):
        ax.hist(data.dropna(), bins=bins, color=color(0), edgecolor="white", **kwargs)
        ax.set_xlabel(data.name or "value")
    else:
        columns = (
            [column] if isinstance(column, str) else list(column) if column is not None else numeric_columns(data)
        )
        for i, col in enumerate(columns):
            ax.hist(
                data[col].dropna(),
                bins=bins,
                color=color(i),
                alpha=0.6 if len(columns) > 1 else 1.0,
                edgecolor="white",
                label=col,
                **kwargs,
            )
        if len(columns) > 1:
            ax.legend(frameon=False)
        else:
            ax.set_xlabel(columns[0])

    ax.set_ylabel("frequency")
    ax.set_title(title or "")
    apply_style(ax)
    return ax
