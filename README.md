# vizl

MSDS-610-01 Visualization Library

A lightweight visualization library for **pandas Series and DataFrames only**.
`vizl` draws charts directly from pandas objects with matplotlib as its
rendering backend, using a colorblind-safe default palette.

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
vizl.heatmap(df)

s = df["revenue"]
vizl.hist(s, bins=10)
vizl.box(s)
```

Charts are also available as a pandas accessor:

```python
df.vizl.line(x="month", y="revenue")
s.vizl.hist()
```

Every function validates that its input is a pandas `Series` or `DataFrame`
and returns the matplotlib `Axes` it drew on, so charts can be further
customized or combined into subplots.

## Functions

| Function | Series | DataFrame |
|---|---|---|
| `line(data, x=None, y=None, ...)` | index vs. values | line per column in `y` |
| `bar(data, x=None, y=None, ...)` | bar per index label | bars for column(s) in `y` |
| `hist(data, column=None, bins=30, ...)` | histogram of values | histogram of `column`(s) |
| `scatter(data, x=None, y=None, hue=None, ...)` | index vs. values | requires `x`, `y`; optional `hue` |
| `box(data, columns=None, ...)` | single box | box per column |
| `heatmap(data, ...)` | not supported | correlation heatmap |

## Development

```bash
pip install -e ".[dev]"
pytest
```
