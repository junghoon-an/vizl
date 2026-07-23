# vizl

MSDS-610-01 Visualization Library

A minimal (<200 line) visualization library for **pandas Series and DataFrames
only**. `vizl` draws charts directly from pandas objects with matplotlib as its
backend, using a colorblind-safe default palette.

## Install

```bash
pip install -e .
```

## Usage

Every chart takes the data first and, optionally, a `PlotSpec` bundling the
axis mapping and title. This keeps each function to two parameters while
matplotlib styling arguments still pass through as keywords.

```python
import pandas as pd
import vizl
from vizl import PlotSpec

df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr"],
    "revenue": [120, 150, 130, 170],
    "cost": [80, 90, 85, 95],
})

vizl.line(df, PlotSpec(x="month", y=["revenue", "cost"], title="Revenue vs. Cost"))
vizl.bar(df, PlotSpec(x="month", y="revenue"))
vizl.scatter(df, PlotSpec(x="revenue", y="cost"))

s = df["revenue"]
vizl.hist(s, PlotSpec(bins=10))
vizl.box(s)
```

Charts are also available as a pandas accessor:

```python
df.vizl.line(PlotSpec(x="month", y="revenue"))
s.vizl.hist()
```

Every function validates its input is a pandas `Series`/`DataFrame` and returns
the matplotlib `Axes` it drew on, so charts can be customized or combined.

## Functions

Each function has the signature `func(data, spec=None, **kwargs)`, where `spec`
is a `PlotSpec` and `**kwargs` are forwarded to the underlying matplotlib call.

| Function | Series | DataFrame |
|---|---|---|
| `line(data, spec)` | index vs. values | line per column in `spec.y` |
| `bar(data, spec)` | bar per index label | grouped bars for `spec.y` |
| `hist(data, spec)` | histogram of values | histogram of `spec.column`(s) |
| `scatter(data, spec)` | index vs. values | requires `spec.x`, `spec.y` |
| `box(data, spec)` | single box | box per column in `spec.columns` |

`PlotSpec` fields: `x`, `y`, `column`, `columns`, `bins` (default 30), `ax`,
`title`.

## Project structure

```
vizl/
├── src/
│   └── vizl/
│       ├── __init__.py   # public API (re-exports from core)
│       └── core.py       # chart implementations + .vizl accessor
├── data/
│   └── sample_timeseries.csv   # example dataset for the charts
├── tests/
├── README.md
├── pyproject.toml
└── LICENSE
```

## Run it on the example dataset

The repo ships `data/sample_timeseries.csv` — a 40-row dataset that loads with
`pandas.read_csv` and plots directly. It has a string `date` column, an integer
`day`, and numeric series `revenue`, `cost`, `profit`, and `units`, including a
couple of `NaN` gaps, a zero, and negative values so the charts are exercised on
realistic edges.

**One important thing to know:** every `vizl` function *draws on* and *returns* a
matplotlib `Axes` — it does **not** call `plt.show()` or save anything for you.
That's deliberate (it lets you compose or restyle charts), but it means you have
to display or save the figure yourself, or running the code appears to do
nothing.

### 1. Install

```bash
pip install -e .
```

### 2. Save the whole script below as `run_example.py`

```python
import pandas as pd
import matplotlib.pyplot as plt

import vizl
from vizl import PlotSpec

# Load the shipped dataset (run from the repo root, or use an absolute path).
df = pd.read_csv("data/sample_timeseries.csv")

# Each call returns the Axes it drew on; grab the parent Figure to save it.
line = vizl.line(df, PlotSpec(x="date", y=["revenue", "cost", "profit"],
                              title="Revenue, cost & profit"))
bar = vizl.bar(df, PlotSpec(x="date", y=["revenue", "cost"], title="Revenue vs. cost"))
scat = vizl.scatter(df, PlotSpec(x="revenue", y="cost", title="Revenue vs. cost"))
hist = vizl.hist(df, PlotSpec(column=["revenue", "profit"], bins=12, title="Distributions"))
box = vizl.box(df, PlotSpec(columns=["revenue", "cost", "profit", "units"], title="Spread"))

for ax in (line, bar, scat, hist, box):
    ax.figure.tight_layout()

plt.show()          # opens the figures in an interactive window
```

### 3. Run it

```bash
python run_example.py
```

If you have a GUI backend, five chart windows open. In a **headless** environment
(a server, CI, or a plain SSH session) there's no display, so either save the
figures to files instead of calling `plt.show()`:

```python
line.figure.savefig("line.png", dpi=120)   # in place of / in addition to plt.show()
```

…or force a non-interactive backend at the very top of the script, before
importing `vizl` or `pyplot`:

```python
import matplotlib
matplotlib.use("Agg")   # renders to files only; no window
```

### Using the pandas accessor instead

The same charts are reachable directly off any DataFrame/Series once `vizl` is
imported:

```python
import vizl  # registers the .vizl accessor

df.vizl.line(PlotSpec(x="date", y="revenue"))
df["revenue"].vizl.hist(PlotSpec(bins=12))
```

## Interactive dashboard

`vizl.dashboard(df)` opens a matplotlib window where you can change the
visualization live — no code edits required:

- a **radio** selects the chart type (line / bar / hist / scatter / box);
- **checkboxes** toggle which numeric series are drawn;
- a **slider** sets the histogram bin count.

Every change redraws through the same styled `vizl` functions.

```python
import pandas as pd
import vizl

df = pd.read_csv("data/sample_timeseries.csv")
vizl.dashboard(df).show()   # opens the interactive window
```

Or launch it straight from the shipped dataset:

```bash
python -m vizl.dashboard data/sample_timeseries.csv
```

The dashboard needs an interactive matplotlib backend (the default on a
desktop). In a headless environment you can still build it and drive it
programmatically — `d = vizl.dashboard(df); d._on_kind("bar")` — then
`d.fig.savefig(...)`.

## Styling

Charts follow the SIEI data-visualization style guide: a colorblind-friendly
categorical palette, faint horizontal reference lines, no boxed border,
tick marks removed, thousands-separated y-axis labels, and a left-aligned
bold takeaway title. The functions return the `Axes`, so you can still layer
your own matplotlib styling on top.

## Development

```bash
pip install -e ".[dev]"
pytest
```
