import matplotlib.pyplot as plt
import pandas as pd

from ._style import INK_PRIMARY
from ._validate import numeric_columns, require_pandas


def heatmap(data, ax=None, title=None, cmap="Blues", annot=True, **kwargs):
    """Draw a correlation heatmap for a DataFrame's numeric columns.

    Series carry no column-to-column relationship, so this function
    requires a DataFrame with at least two numeric columns.

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if isinstance(data, pd.Series):
        raise ValueError("heatmap requires a DataFrame with at least two numeric columns")

    corr = data[numeric_columns(data)].corr()
    if ax is None:
        _, ax = plt.subplots()

    im = ax.imshow(corr.values, cmap=cmap, vmin=-1, vmax=1, **kwargs)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.columns)))
    ax.set_yticklabels(corr.columns)

    if annot:
        for i in range(len(corr.columns)):
            for j in range(len(corr.columns)):
                value = corr.values[i, j]
                text_color = "white" if abs(value) > 0.6 else INK_PRIMARY
                ax.text(j, i, f"{value:.2f}", ha="center", va="center", color=text_color, fontsize=8)

    ax.figure.colorbar(im, ax=ax, shrink=0.8)
    ax.set_title(title or "correlation")
    return ax
