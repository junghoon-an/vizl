"""Core exploratory-data-analysis helpers built on pandas.

Every function takes a :class:`pandas.DataFrame` (or a CSV path where noted)
and returns a plain Python object -- a dict, a DataFrame, or a string. Nothing
prints as a side effect; ``quick_report`` returns a string for you to print.
"""

import os

import pandas as pd


def load_csv(path):
    """Read a CSV file into a DataFrame.

    Thin wrapper around :func:`pandas.read_csv` that raises a clear
    ``FileNotFoundError`` when the path does not exist.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError("No CSV file found at: {}".format(path))
    return pd.read_csv(path)


def shape_summary(df):
    """Return row count, column count, and column names as a dict."""
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
    }


def dtype_summary(df):
    """Return a dict mapping each column name to its dtype as a string."""
    return {str(col): str(dtype) for col, dtype in df.dtypes.items()}


def missing_summary(df):
    """Return per-column missing counts and percentages, sorted descending.

    The result is a DataFrame indexed by column name with the columns
    ``missing_count`` and ``missing_percent``. Percentages are 0.0 for an
    empty DataFrame rather than NaN.
    """
    counts = df.isna().sum()
    rows = len(df)
    percents = (counts / rows * 100).round(2) if rows else counts * 0.0
    out = pd.DataFrame({"missing_count": counts, "missing_percent": percents})
    return out.sort_values("missing_count", ascending=False)


def numeric_summary(df):
    """Return ``describe()`` for numeric columns only.

    Returns an empty DataFrame when the input has no numeric columns.
    """
    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        return pd.DataFrame()
    return numeric.describe()


def categorical_summary(df, top_n=5):
    """Summarize each non-numeric column.

    For every non-numeric column the result maps the column name to a dict
    with ``unique`` (number of distinct values, ignoring NaN) and ``top``
    (an ordered dict of the ``top_n`` most frequent values and their counts).
    """
    summary = {}
    for col in df.select_dtypes(exclude="number").columns:
        counts = df[col].value_counts().head(top_n)
        summary[str(col)] = {
            "unique": int(df[col].nunique(dropna=True)),
            "top": {str(value): int(count) for value, count in counts.items()},
        }
    return summary


def correlation_matrix(df):
    """Return the Pearson correlation matrix for numeric columns.

    Returns an empty DataFrame when fewer than two numeric columns exist.
    """
    numeric = df.select_dtypes(include="number")
    if numeric.shape[1] < 2:
        return pd.DataFrame()
    return numeric.corr(method="pearson")


def quick_report(df, top_n=5):
    """Stitch the summaries above into a human-readable multi-line string.

    Intended for ``print(quick_report(df))``. Sections that do not apply --
    no numeric columns, no categorical columns, nothing missing -- say so
    instead of being omitted.
    """
    shape = shape_summary(df)
    lines = [
        "=== simple-eda quick report ===",
        "",
        "Shape: {} rows x {} columns".format(shape["rows"], shape["columns"]),
        "Columns: {}".format(", ".join(str(c) for c in shape["column_names"]) or "(none)"),
        "",
        "--- Dtypes ---",
    ]
    dtypes = dtype_summary(df)
    lines.extend(
        ["  {}: {}".format(col, dtype) for col, dtype in dtypes.items()] or ["  (no columns)"]
    )

    lines += ["", "--- Missing values ---"]
    missing = missing_summary(df)
    missing = missing[missing["missing_count"] > 0]
    if missing.empty:
        lines.append("  No missing values.")
    else:
        for col, row in missing.iterrows():
            lines.append(
                "  {}: {} ({}%)".format(col, int(row["missing_count"]), row["missing_percent"])
            )

    lines += ["", "--- Numeric summary ---"]
    numeric = numeric_summary(df)
    lines.append(numeric.to_string() if not numeric.empty else "  No numeric columns.")

    lines += ["", "--- Categorical summary ---"]
    categorical = categorical_summary(df, top_n=top_n)
    if not categorical:
        lines.append("  No categorical columns.")
    for col, info in categorical.items():
        top = ", ".join("{}={}".format(k, v) for k, v in info["top"].items()) or "(no values)"
        lines.append("  {}: {} unique | top: {}".format(col, info["unique"], top))

    lines += ["", "--- Correlations (Pearson) ---"]
    corr = correlation_matrix(df)
    lines.append(corr.round(3).to_string() if not corr.empty else "  Need 2+ numeric columns.")

    return "\n".join(lines)
