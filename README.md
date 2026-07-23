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

```python
import pandas as pd
import vizl

df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr"],
    "revenue": [120, 150, 130, 170],
    "cost": [80, 90, 85, 95],
})

vizl.line(df, x="month", y=["revenue", "cost"], title="Revenue vs. Cost")
vizl.bar(df, x="month", y="revenue")
vizl.scatter(df, x="revenue", y="cost")

s = df["revenue"]
vizl.hist(s, bins=10)
vizl.box(s)
```

Charts are also available as a pandas accessor:

```python
df.vizl.line(x="month", y="revenue")
s.vizl.hist()
```

Every function validates its input is a pandas `Series`/`DataFrame` and returns
the matplotlib `Axes` it drew on, so charts can be customized or combined.

## Functions

| Function | Series | DataFrame |
|---|---|---|
| `line(data, x=None, y=None, ...)` | index vs. values | line per column in `y` |
| `bar(data, x=None, y=None, ...)` | bar per index label | grouped bars for `y` |
| `hist(data, column=None, bins=30, ...)` | histogram of values | histogram of `column`(s) |
| `scatter(data, x=None, y=None, ...)` | index vs. values | requires `x`, `y` |
| `box(data, columns=None, ...)` | single box | box per column |

## Project structure

```
vizl/
├── src/
│   └── vizl/
│       ├── __init__.py   # public API (re-exports from core)
│       └── core.py       # chart implementations + .vizl accessor
├── tests/
├── README.md
├── pyproject.toml
└── LICENSE
```

## Development

```bash
pip install -e ".[dev]"
pytest
```
