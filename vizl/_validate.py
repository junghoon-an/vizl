"""Input validation shared by every chart function.

vizl draws only from pandas Series/DataFrame objects -- these helpers keep
that contract enforced consistently across the whole library.
"""

import pandas as pd


def require_pandas(data, name="data"):
    if not isinstance(data, (pd.Series, pd.DataFrame)):
        raise TypeError(
            f"vizl only plots pandas Series/DataFrame objects, "
            f"got {type(data).__name__} for '{name}'"
        )


def numeric_columns(df):
    cols = df.select_dtypes(include="number").columns.tolist()
    if not cols:
        raise ValueError("DataFrame has no numeric columns to plot")
    return cols
