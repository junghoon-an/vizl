import matplotlib.pyplot as plt
import pandas as pd

from ._style import INK_PRIMARY, apply_style, color
from ._validate import numeric_columns, require_pandas


def box(data, columns=None, ax=None, title=None, **kwargs):
    """Draw a box plot from a pandas Series or DataFrame.

    Series: a single box summarizing its values.
    DataFrame: one box per column in ``columns`` (all numeric columns by
    default).

    Returns the matplotlib Axes the chart was drawn on.
    """
    require_pandas(data)
    if ax is None:
        _, ax = plt.subplots()

    if isinstance(data, pd.Series):
        values = [data.dropna().values]
        labels = [data.name or "value"]
    else:
        cols = [columns] if isinstance(columns, str) else list(columns) if columns is not None else numeric_columns(data)
        values = [data[col].dropna().values for col in cols]
        labels = cols

    bp = ax.boxplot(values, patch_artist=True, **kwargs)
    ax.set_xticks(range(1, len(labels) + 1))
    ax.set_xticklabels(labels, rotation=45 if len(labels) > 4 else 0, ha="right" if len(labels) > 4 else "center")

    for i, box_patch in enumerate(bp["boxes"]):
        box_patch.set_facecolor(color(i))
        box_patch.set_alpha(0.7)
        box_patch.set_edgecolor(color(i))
    for median in bp["medians"]:
        median.set_color(INK_PRIMARY)

    ax.set_title(title or "")
    apply_style(ax)
    return ax
