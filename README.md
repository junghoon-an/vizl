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

## Sample data

`data/sample_timeseries.csv` is a 40-row dataset that loads with
`pandas.read_csv` and plots directly:

```python
import pandas as pd
import vizl
from vizl import PlotSpec

df = pd.read_csv("data/sample_timeseries.csv")
vizl.line(df, PlotSpec(x="date", y=["revenue", "cost", "profit"], title="Sample"))
```

It has a string `date` column, an integer `day`, and numeric series
`revenue`, `cost`, `profit`, and `units` — including a couple of `NaN` gaps,
a zero, and negative values so the charts are exercised on realistic edges.

## Development

```bash
pip install -e ".[dev]"
pytest
```
