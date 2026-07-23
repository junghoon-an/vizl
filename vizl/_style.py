"""Default palette and chart chrome shared by every vizl chart.

Colors are a validated categorical palette (colorblind-safe, fixed hue
order) so multi-series charts stay distinguishable without relying on
color alone.
"""

CATEGORICAL_PALETTE = [
    "#2a78d6",  # blue
    "#eb6834",  # orange
    "#1baf7a",  # aqua
    "#eda100",  # yellow
    "#e87ba4",  # magenta
    "#008300",  # green
    "#4a3aa7",  # violet
    "#e34948",  # red
]

INK_PRIMARY = "#0b0b0b"
INK_MUTED = "#898781"
GRID_COLOR = "#e1e0d9"
AXIS_COLOR = "#c3c2b7"
SURFACE = "#fcfcfb"


def color(i):
    return CATEGORICAL_PALETTE[i % len(CATEGORICAL_PALETTE)]


def apply_style(ax, grid=True):
    ax.set_facecolor(SURFACE)
    if grid:
        ax.grid(True, color=GRID_COLOR, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(AXIS_COLOR)
    ax.spines["bottom"].set_color(AXIS_COLOR)
    ax.tick_params(colors=INK_MUTED, labelcolor=INK_MUTED)
    ax.title.set_color(INK_PRIMARY)
    ax.xaxis.label.set_color(INK_MUTED)
    ax.yaxis.label.set_color(INK_MUTED)
    return ax
