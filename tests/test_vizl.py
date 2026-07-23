import matplotlib

matplotlib.use("Agg")

import matplotlib.axes
import pandas as pd
import pytest

import vizl

SERIES = pd.Series([1, 3, 2, 5, 4], name="value")
FRAME = pd.DataFrame(
    {
        "category": ["a", "b", "c", "d"],
        "score": [10, 20, 15, 25],
        "count": [3, 7, 2, 9],
    }
)


@pytest.mark.parametrize("func", [vizl.line, vizl.bar, vizl.hist, vizl.scatter, vizl.box])
def test_rejects_non_pandas_input(func):
    with pytest.raises(TypeError):
        func([1, 2, 3])


def test_line_on_series():
    ax = vizl.line(SERIES)
    assert isinstance(ax, matplotlib.axes.Axes)


def test_bar_on_dataframe():
    ax = vizl.bar(FRAME, x="category", y="score")
    assert isinstance(ax, matplotlib.axes.Axes)


def test_hist_on_series():
    ax = vizl.hist(SERIES, bins=5)
    assert isinstance(ax, matplotlib.axes.Axes)


def test_scatter_requires_x_and_y_for_dataframe():
    with pytest.raises(ValueError):
        vizl.scatter(FRAME)


def test_scatter_on_dataframe():
    ax = vizl.scatter(FRAME, x="score", y="count")
    assert isinstance(ax, matplotlib.axes.Axes)


def test_box_on_dataframe():
    ax = vizl.box(FRAME, columns=["score", "count"])
    assert isinstance(ax, matplotlib.axes.Axes)


def test_heatmap_on_dataframe():
    ax = vizl.heatmap(FRAME)
    assert isinstance(ax, matplotlib.axes.Axes)


def test_heatmap_rejects_series():
    with pytest.raises(ValueError):
        vizl.heatmap(SERIES)


def test_dataframe_accessor():
    ax = FRAME.vizl.bar(x="category", y="score")
    assert isinstance(ax, matplotlib.axes.Axes)


def test_series_accessor():
    ax = SERIES.vizl.line()
    assert isinstance(ax, matplotlib.axes.Axes)
