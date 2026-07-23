"""Interactive matplotlib dashboard for exploring a DataFrame with vizl.

``Dashboard`` wires matplotlib widgets to the chart functions in
:mod:`vizl.core`, letting a user change the visualization live:

* a **radio** picks the chart type (line/bar/hist/scatter/box);
* **checkboxes** toggle which numeric series are shown;
* a **slider** sets the histogram bin count.

Every change rebuilds the chart through the ordinary ``vizl`` functions, so
the dashboard inherits the same SIEI styling as static charts. Launch it with
``vizl.dashboard(df).show()`` or ``python -m vizl.dashboard <csv>``.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.widgets import CheckButtons, RadioButtons, Slider

from .core import PlotSpec, bar, box, hist, line, scatter

# Ordered chart registry the radio buttons expose.
CHARTS = {"line": line, "bar": bar, "hist": hist, "scatter": scatter, "box": box}


class Dashboard:
    """An interactive control panel + chart bound to one DataFrame."""

    def __init__(self, data):
        if not isinstance(data, pd.DataFrame):
            raise TypeError(
                f"dashboard requires a pandas DataFrame, got {type(data).__name__}"
            )
        self.data = data
        self.numeric = data.select_dtypes("number").columns.tolist()
        if not self.numeric:
            raise ValueError("DataFrame has no numeric columns to plot")
        others = data.select_dtypes(exclude="number").columns.tolist()
        self.x = others[0] if others else None
        self.kind = "line"
        self.active = dict.fromkeys(self.numeric, True)
        self.bins = 20
        self._build()

    # -- layout -----------------------------------------------------------
    def _build(self):
        self.fig = plt.figure(figsize=(11, 6))
        self.fig.canvas.manager.set_window_title("vizl dashboard") if getattr(
            self.fig.canvas, "manager", None
        ) else None
        self.ax = self.fig.add_axes([0.34, 0.12, 0.62, 0.78])

        ax_kind = self.fig.add_axes([0.03, 0.58, 0.24, 0.32])
        ax_kind.set_title("Chart type", loc="left", fontsize=10, fontweight="bold")
        self.radio = RadioButtons(ax_kind, list(CHARTS))
        self.radio.on_clicked(self._on_kind)

        ax_series = self.fig.add_axes([0.03, 0.22, 0.24, 0.30])
        ax_series.set_title("Series", loc="left", fontsize=10, fontweight="bold")
        self.check = CheckButtons(ax_series, self.numeric, list(self.active.values()))
        self.check.on_clicked(self._on_series)

        ax_bins = self.fig.add_axes([0.06, 0.10, 0.18, 0.03])
        self.slider = Slider(ax_bins, "bins", 5, 50, valinit=self.bins, valstep=1)
        self.slider.on_changed(self._on_bins)

        self._redraw()

    # -- state -> PlotSpec ------------------------------------------------
    def _selected(self):
        chosen = [c for c in self.numeric if self.active[c]]
        return chosen or self.numeric[:1]

    def _spec(self):
        cols = self._selected()
        if self.kind == "scatter":
            x, y = cols[0], (cols[1] if len(cols) > 1 else cols[0])
            return PlotSpec(ax=self.ax, x=x, y=y, title=f"{y} vs. {x}")
        if self.kind == "hist":
            return PlotSpec(ax=self.ax, column=cols, bins=int(self.bins),
                            title="Distribution")
        if self.kind == "box":
            return PlotSpec(ax=self.ax, columns=cols, title="Spread by series")
        return PlotSpec(ax=self.ax, x=self.x, y=cols, title=self.kind.title())

    # -- widget callbacks -------------------------------------------------
    def _redraw(self, _=None):
        self.ax.clear()
        CHARTS[self.kind](self.data, self._spec())
        self.fig.canvas.draw_idle()

    def _on_kind(self, label):
        self.kind = label
        self._redraw()

    def _on_series(self, label):
        self.active[label] = not self.active[label]
        self._redraw()

    def _on_bins(self, value):
        self.bins = value
        self._redraw()

    def show(self):
        """Display the dashboard window and return the Figure."""
        plt.show()
        return self.fig


def dashboard(data):
    """Build an interactive :class:`Dashboard` for a pandas DataFrame."""
    return Dashboard(data)


if __name__ == "__main__":  # pragma: no cover - manual launch helper
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_timeseries.csv"
    dashboard(pd.read_csv(path)).show()
