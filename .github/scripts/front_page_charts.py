"""SVG charts for the "IDC in numbers" section of the documentation front page.

Each chart is written twice, for GitBook's light and dark themes. The charts
are plain SVG built from strings: text stays text (searchable, crisp at any
size), and nothing beyond the standard library is needed.

Styling follows a small set of rules: thin bars with a rounded data end,
hairline grid lines, text in neutral inks (never in a series color), a value
label at the end of each bar or line, and one color per data type that does
not change between releases.
"""

from __future__ import annotations

import html
import math

FONT = ("Inter, system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, "
        "sans-serif")

# Colors per theme. The categorical slots are validated for color-vision
# deficiency against each theme's surface; "on_fill" is the ink for text set
# inside a colored bar.
THEMES = {
    "light": {
        "ink": "#191919", "muted": "#666666", "grid": "#e7e7e7",
        "axis": "#c2c2c2", "on_fill": "#ffffff",
        "categorical": ("#257de0", "#f47230", "#00b894"),
    },
    "dark": {
        "ink": "#efefef", "muted": "#9c9c9c", "grid": "#303030",
        "axis": "#474747", "on_fill": "#ffffff",
        "categorical": ("#338ced", "#e76624", "#00a888"),
    },
}

TITLE_SIZE = 14
TEXT_SIZE = 12
HEADER_HEIGHT = 50  # title and subtitle


def text_width(text: str, size: float) -> float:
    """Generous estimate of rendered text width in a sans-serif font."""
    return len(text) * size * 0.58


def _esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def _f(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def _text(x: float, y: float, text: str, fill: str, size: float = TEXT_SIZE,
          anchor: str = "start", weight: int = 400) -> str:
    return (f'<text x="{_f(x)}" y="{_f(y)}" font-size="{size}" fill="{fill}"'
            f' text-anchor="{anchor}" font-weight="{weight}">{_esc(text)}</text>')


def _header(title: str, subtitle: str, theme: dict) -> list[str]:
    return [_text(0, 16, title, theme["ink"], TITLE_SIZE, weight=600),
            _text(0, 35, subtitle, theme["muted"])]


def _document(width: float, height: float, title: str, parts: list[str]) -> str:
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{_f(width)}"'
        f' height="{_f(height)}" viewBox="0 0 {_f(width)} {_f(height)}"'
        f' role="img" font-family="{_esc(FONT)}">',
        f"<title>{_esc(title)}</title>",
        *parts,
        "</svg>",
        "",
    ])


def _bar_path(x0: float, y: float, length: float, thickness: float) -> str:
    """Horizontal bar, square at the baseline, rounded at the data end."""
    r = min(4.0, length / 2, thickness / 2)
    x1 = x0 + length
    return (f'M{_f(x0)},{_f(y)} H{_f(x1 - r)} A{_f(r)},{_f(r)} 0 0 1 '
            f'{_f(x1)},{_f(y + r)} V{_f(y + thickness - r)} A{_f(r)},{_f(r)} '
            f'0 0 1 {_f(x1 - r)},{_f(y + thickness)} H{_f(x0)} Z')


def nice_ticks(vmax: float, intervals: int = 4) -> list[float]:
    """Round tick values from 0 to at least vmax, about `intervals` apart."""
    if vmax <= 0:
        return [0, 1]
    raw = vmax / intervals
    magnitude = 10 ** math.floor(math.log10(raw))
    step = next(m * magnitude for m in (1, 2, 2.5, 5, 10) if m * magnitude >= raw)
    count = math.ceil(vmax / step - 1e-9)
    return [i * step for i in range(count + 1)]


def segmented_bar(title: str, subtitle: str, parts: list[tuple[str, float]],
                  theme: dict, width: float = 720) -> str:
    """One whole split into a few parts: share on each part, names below."""
    colors = theme["categorical"]
    total = sum(value for _, value in parts)
    bar_y, bar_h, gap = HEADER_HEIGHT + 4, 28, 2
    out = _header(title, subtitle, theme)
    out.append(f'<clipPath id="bar"><rect x="0" y="{bar_y}" width="{_f(width)}"'
               f' height="{bar_h}" rx="4"/></clipPath>')
    out.append('<g clip-path="url(#bar)">')
    x = 0.0
    usable = width - gap * (len(parts) - 1)
    labels = []
    for i, (_, value) in enumerate(parts):
        w = usable * value / total
        out.append(f'<rect x="{_f(x)}" y="{bar_y}" width="{_f(w)}"'
                   f' height="{bar_h}" fill="{colors[i]}"/>')
        share = f"{100 * value / total:.0f}%"
        if text_width(share, TEXT_SIZE) + 16 <= w:
            labels.append(_text(x + w / 2, bar_y + bar_h / 2 + 4, share,
                                theme["on_fill"], anchor="middle", weight=600))
        x += w + gap
    out.append("</g>")
    out += labels

    # Legend: swatch and name per part, wrapping onto new rows as needed.
    x, y = 0.0, bar_y + bar_h + 24
    for i, (name, _) in enumerate(parts):
        item = 16 + text_width(name, TEXT_SIZE) + 20
        if x > 0 and x + item > width:
            x, y = 0.0, y + 20
        out.append(f'<rect x="{_f(x)}" y="{_f(y - 9)}" width="10" height="10"'
                   f' rx="2" fill="{colors[i]}"/>')
        out.append(_text(x + 16, y, name, theme["muted"]))
        x += item
    return _document(width, y + 6, title, out)


RANK_TOP, RANK_ROW, RANK_THICKNESS = HEADER_HEIGHT + 4, 25, 15


def ranked_bars_height(n_rows: int) -> float:
    return RANK_TOP + n_rows * RANK_ROW - (RANK_ROW - RANK_THICKNESS) + 6


def ranked_bars(title: str, subtitle: str, rows: list[tuple[str, float]],
                theme: dict, width: float = 380) -> str:
    """Ranked horizontal bars in one color, each value at the bar's tip."""
    color = theme["categorical"][0]
    label_w = max(text_width(label, TEXT_SIZE) for label, _ in rows) + 10
    value_w = max(text_width(f"{v:,.0f}", TEXT_SIZE) for _, v in rows) + 8
    x0, top, row_h, thickness = label_w, RANK_TOP, RANK_ROW, RANK_THICKNESS
    span = width - x0 - value_w
    vmax = max(v for _, v in rows)
    out = _header(title, subtitle, theme)
    for i, (label, value) in enumerate(rows):
        y = top + i * row_h
        length = span * value / vmax
        out.append(_text(x0 - 10, y + thickness / 2 + 4, label, theme["ink"],
                         anchor="end"))
        out.append(f'<path d="{_bar_path(x0, y, length, thickness)}"'
                   f' fill="{color}"/>')
        out.append(_text(x0 + length + 6, y + thickness / 2 + 4,
                         f"{value:,.0f}", theme["muted"]))
    bottom = top + len(rows) * row_h - (row_h - thickness)
    out.append(f'<line x1="{_f(x0)}" y1="{top - 4}" x2="{_f(x0)}"'
               f' y2="{_f(bottom + 4)}" stroke="{theme["axis"]}"'
               ' stroke-width="1"/>')
    return _document(width, ranked_bars_height(len(rows)), title, out)


def growth_line(title: str, subtitle: str, points: list[tuple[str, float]],
                unit: str, theme: dict, width: float = 380,
                height: float = 300) -> str:
    """A line over ordered categories, with a light area wash and end label."""
    color = theme["categorical"][0]
    ticks = nice_ticks(max(v for _, v in points))
    end_label = f"{points[-1][1]:,.1f} {unit}"
    left = text_width(f"{ticks[-1]:g}", TEXT_SIZE) + 8
    right = text_width(end_label, TEXT_SIZE) + 14
    top, bottom = HEADER_HEIGHT + 10, height - 22
    plot_w, plot_h = width - left - right, bottom - top

    def px(i: int) -> float:
        return left + plot_w * i / max(1, len(points) - 1)

    def py(v: float) -> float:
        return bottom - plot_h * v / ticks[-1]

    out = _header(title, subtitle, theme)
    for t in ticks:
        stroke = theme["axis"] if t == 0 else theme["grid"]
        out.append(f'<line x1="{_f(left)}" y1="{_f(py(t))}"'
                   f' x2="{_f(width - right + 6)}" y2="{_f(py(t))}"'
                   f' stroke="{stroke}" stroke-width="1"/>')
        out.append(_text(left - 8, py(t) + 4, f"{t:g}", theme["muted"],
                         anchor="end"))
    # Label the first category, every fifth one and the last, keeping labels
    # at least three steps apart.
    labelled = [0] + [i for i in range(1, len(points)) if (i + 1) % 5 == 0]
    if len(points) - 1 - labelled[-1] >= 3:
        labelled.append(len(points) - 1)
    elif labelled[-1] != len(points) - 1:
        labelled[-1] = len(points) - 1
    for i in labelled:
        out.append(_text(px(i), height - 4, points[i][0], theme["muted"],
                         anchor="middle"))

    line = " L".join(f"{_f(px(i))},{_f(py(v))}" for i, (_, v) in enumerate(points))
    out.append(f'<path d="M{line} L{_f(px(len(points) - 1))},{_f(bottom)}'
               f' L{_f(left)},{_f(bottom)} Z" fill="{color}" fill-opacity="0.1"/>')
    out.append(f'<path d="M{line}" fill="none" stroke="{color}"'
               ' stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    end_x, end_y = px(len(points) - 1), py(points[-1][1])
    out.append(f'<circle cx="{_f(end_x)}" cy="{_f(end_y)}" r="4" fill="{color}"/>')
    out.append(_text(end_x + 8, end_y + 4, end_label, theme["ink"], weight=600))
    return _document(width, height, title, out)
