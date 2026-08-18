# simple-eda

A tiny pandas-powered toolkit that turns a DataFrame into quick exploratory-data-analysis summaries.

## Install

From the project root (the folder holding `pyproject.toml`):

```bash
pip install -e .
```

## Usage

```python
import simple_eda

df = simple_eda.load_csv("data/my_data.csv")
print(simple_eda.quick_report(df))
```

Or import the functions directly:

```python
from simple_eda import missing_summary, numeric_summary

print(missing_summary(df))
print(numeric_summary(df))
```

## Available functions

`load_csv`, `shape_summary`, `dtype_summary`, `missing_summary`, `numeric_summary`, `categorical_summary`, `correlation_matrix`, `quick_report`

## Note on the package name

The import name is `simple_eda` and the distribution name is `simple-eda`. PyPI
distribution names must be globally unique, so pick a different, unclaimed name
in `pyproject.toml` (and rename the folder under `src/` if you also want a
different import name) before publishing.

## License

MIT — see [LICENSE](LICENSE).
