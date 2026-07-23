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
    assert isinstance(vizl.line(SERIES), matplotlib.axes.Axes)


def test_bar_on_dataframe():
    assert isinstance(
        vizl.bar(FRAME, vizl.PlotSpec(x="category", y="score")), matplotlib.axes.Axes
    )


def test_hist_on_series():
    assert isinstance(vizl.hist(SERIES, vizl.PlotSpec(bins=5)), matplotlib.axes.Axes)


def test_scatter_requires_x_and_y_for_dataframe():
    with pytest.raises(ValueError):
        vizl.scatter(FRAME)


def test_scatter_on_dataframe():
    assert isinstance(
        vizl.scatter(FRAME, vizl.PlotSpec(x="score", y="count")), matplotlib.axes.Axes
    )


def test_box_on_dataframe():
    assert isinstance(
        vizl.box(FRAME, vizl.PlotSpec(columns=["score", "count"])), matplotlib.axes.Axes
    )


def test_dataframe_accessor():
    assert isinstance(
        FRAME.vizl.bar(vizl.PlotSpec(x="category", y="score")), matplotlib.axes.Axes
    )


def test_series_accessor():
    assert isinstance(SERIES.vizl.line(), matplotlib.axes.Axes)


# --- interactive dashboard ------------------------------------------------

import matplotlib.figure  # noqa: E402


def test_dashboard_requires_dataframe():
    with pytest.raises(TypeError):
        vizl.dashboard(SERIES)


def test_dashboard_builds_figure():
    d = vizl.dashboard(FRAME)
    assert isinstance(d.fig, matplotlib.figure.Figure)
    assert d.numeric == ["score", "count"]
    assert d.x == "category"
    assert d.ax.has_data()


def test_dashboard_switches_every_chart_type():
    d = vizl.dashboard(FRAME)
    for kind in ("line", "bar", "hist", "scatter", "box"):
        d._on_kind(kind)
        assert d.kind == kind
        assert d.ax.has_data()


def test_dashboard_series_toggle_and_bins_update():
    d = vizl.dashboard(FRAME)
    d._on_series("count")  # toggle "count" off -> only "score" remains
    assert d._selected() == ["score"]
    d._on_series("score")  # toggle the last one off -> falls back to first
    assert d._selected() == ["score"]
    d._on_bins(12)
    assert d.bins == 12
    assert d.ax.has_data()
