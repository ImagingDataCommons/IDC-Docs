#!/usr/bin/env python3
"""Regenerate the "IDC in numbers" section of the documentation front page.

The numbers come from the parquet files that idc-index-data publishes for each
release. The script rewrites README.md from the "## IDC in numbers" heading up
to the next "## " heading, and refreshes the rounded figures quoted in the
Highlights list. Everything else in README.md is left as it is.

    python update_front_page_stats.py --data-dir DIR [--readme README.md]

DIR must hold idc_index.parquet, collections_index.parquet,
analysis_results_index.parquet and version_metadata_index.parquet.
"""

from __future__ import annotations

import argparse
import datetime
import json
import math
import os
import re
import sys
from pathlib import Path

import duckdb

SECTION_HEADING = "## IDC in numbers"

# DICOM Modality values of objects derived from images (annotations,
# segmentations, measurements, radiotherapy planning) rather than images.
# Any modality not listed here counts as an image.
DERIVED_MODALITIES = (
    "SEG", "SR", "RTSTRUCT", "RTDOSE", "RTPLAN", "RTRECORD",
    "ANN", "PR", "REG", "RWV", "KO", "M3D", "FID",
)

# Reader-facing names for DICOM Modality values in the chart. A modality
# missing from this map is shown by its DICOM code.
MODALITY_NAMES = {
    "CT": "CT",
    "MR": "MR",
    "PT": "PET",
    "NM": "Nuclear medicine (NM)",
    "MG": "Mammography (MG)",
    "CR": "Computed radiography (CR)",
    "DX": "Digital radiography (DX)",
    "US": "Ultrasound (US)",
    "XA": "X-ray angiography (XA)",
    "RF": "Fluoroscopy (RF)",
    "XC": "Photographs (XC)",
    "SM": "Slide microscopy (SM)",
    "SEG": "Segmentations (SEG)",
    "SR": "Structured reports (SR)",
    "ANN": "Microscopy annotations (ANN)",
    "RTSTRUCT": "RT structure sets (RTSTRUCT)",
    "RTDOSE": "RT dose (RTDOSE)",
    "RTPLAN": "RT plans (RTPLAN)",
    "M3D": "3D models (M3D)",
    "PR": "Presentation states (PR)",
}

# Longest list of new collections or analysis results spelled out by name.
MAX_LISTED = 10

# Chart colors: the first three slots of a categorical palette validated for
# color-vision deficiency on light and dark backgrounds, one per data type
# (1 radiology, 2 slide microscopy, 3 derived), and slot 1 for one-series
# charts. A data type keeps its color from release to release.
TYPE_COLORS = {1: "#257de0", 2: "#f47230", 3: "#00b894"}
SERIES_COLOR = "#257de0"


def connect(data_dir: Path) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    for table in ("idc_index", "collections_index", "analysis_results_index",
                  "version_metadata_index"):
        path = data_dir / f"{table}.parquet"
        if not path.is_file():
            sys.exit(f"error: {path} not found")
        con.read_parquet(str(path)).create_view(table)
    return con


def data_type_sql() -> str:
    derived = ", ".join(f"'{m}'" for m in DERIVED_MODALITIES)
    return (f"CASE WHEN Modality = 'SM' THEN 2 "
            f"WHEN Modality IN ({derived}) THEN 3 ELSE 1 END")


def collect(con: duckdb.DuckDBPyConnection) -> dict:
    s = {}
    version, released = con.execute(
        "SELECT idc_version, version_timestamp FROM version_metadata_index "
        "ORDER BY idc_version DESC LIMIT 1").fetchone()
    s["version"] = int(version)
    s["released"] = datetime.date.fromisoformat(str(released)[:10])

    (s["collections"], s["analysis_results"], s["patients"], s["studies"],
     s["series"], s["files"], s["tb"]) = con.execute(
        "SELECT count(DISTINCT collection_id), count(DISTINCT analysis_result_id),"
        " count(DISTINCT PatientID), count(DISTINCT StudyInstanceUID), count(*),"
        " sum(instanceCount), sum(series_size_MB) / 1e6 FROM idc_index").fetchone()
    if s["series"] == 0:
        sys.exit("error: idc_index is empty")

    # Plain CC BY: the licenses that allow commercial use without conditions
    # beyond attribution (see data/licensing.md).
    s["cc_by_pct"] = con.execute(
        "SELECT 100 * sum(series_size_MB) FILTER (WHERE license_short_name"
        " LIKE 'CC BY %' AND license_short_name NOT LIKE '%NC%')"
        " / sum(series_size_MB) FROM idc_index").fetchone()[0]

    s["by_type"] = con.execute(
        f"SELECT {data_type_sql()} AS t, count(DISTINCT collection_id),"
        " count(DISTINCT PatientID), sum(series_size_MB) / 1e6"
        " FROM idc_index GROUP BY t ORDER BY t").fetchall()

    s["by_modality"] = con.execute(
        "SELECT Modality, count(DISTINCT PatientID) AS n FROM idc_index"
        " GROUP BY Modality ORDER BY n DESC, Modality LIMIT 10").fetchall()

    # Size of the current data by the release that first included it. Every
    # release is listed, so the cumulative line also covers releases that
    # added no series.
    s["growth"] = con.execute(
        "WITH v AS (SELECT series_init_idc_version AS version,"
        "  sum(series_size_MB) AS mb FROM idc_index GROUP BY 1)"
        " SELECT m.idc_version, sum(coalesce(v.mb, 0)) OVER"
        "  (ORDER BY m.idc_version) / 1e6"
        " FROM version_metadata_index m LEFT JOIN v ON v.version = m.idc_version"
        " WHERE m.idc_version <= ? ORDER BY 1", [s["version"]]).fetchall()

    # A collection or analysis result is new if every one of its series
    # first appeared in this release.
    s["new_collections"] = con.execute(
        "WITH n AS (SELECT collection_id FROM idc_index GROUP BY 1"
        "  HAVING min(series_init_idc_version) = ?)"
        " SELECT c.collection_name,"
        "  coalesce((list_filter(c.sources, x -> x.source_type = 'original_data')[1])"
        "   .source_doi, c.sources[1].source_doi)"
        " FROM n JOIN collections_index c USING (collection_id)"
        " ORDER BY lower(c.collection_name)", [s["version"]]).fetchall()
    s["new_analysis_results"] = con.execute(
        "WITH n AS (SELECT analysis_result_id FROM idc_index"
        "  WHERE analysis_result_id IS NOT NULL GROUP BY 1"
        "  HAVING min(series_init_idc_version) = ?)"
        " SELECT a.analysis_result_title, a.source_DOI"
        " FROM n JOIN analysis_results_index a USING (analysis_result_id)"
        " ORDER BY lower(a.analysis_result_title)", [s["version"]]).fetchall()
    s["updated_collections"] = con.execute(
        "SELECT count(*) FROM (SELECT collection_id FROM idc_index GROUP BY 1"
        "  HAVING min(series_init_idc_version) < ?"
        "  AND (max(series_init_idc_version) = ?"
        "       OR max(series_revised_idc_version) = ?))",
        [s["version"]] * 3).fetchone()[0]
    return s


def num(n: float) -> str:
    return f"{n:,.0f}"


def tb(x: float) -> str:
    return f"{x:,.1f} TB"


def md_text(text: str) -> str:
    """Escape text for use as Markdown link text."""
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", text.strip())


def link(text: str, doi: str | None) -> str:
    if not doi:
        return md_text(text)
    url = "https://doi.org/" + doi.strip().replace("(", "%28").replace(")", "%29")
    return f"[{md_text(text)}]({url})"


def listing(items: list[tuple[str, str | None]]) -> str:
    shown = [link(name, doi) for name, doi in items[:MAX_LISTED]]
    if len(items) > MAX_LISTED:
        shown.append(f"and {len(items) - MAX_LISTED} more")
    return ", ".join(shown)


def plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def mermaid_init(theme_variables: dict) -> str:
    return "%%{init: " + json.dumps({"themeVariables": theme_variables}) + "}%%"


def axis_max(x: float) -> int:
    """Round up to a multiple of half a power of ten, so axes end on round ticks.

    Value axes are given explicitly because Mermaid otherwise starts them at the
    smallest value rather than at zero, which distorts bar lengths.
    """
    step = 10 ** math.floor(math.log10(x)) / 2 if x > 0 else 1
    return max(1, int(math.ceil(x / step) * step))


def render(s: dict) -> str:
    v = s["version"]
    released = f"{s['released']:%B} {s['released'].day}, {s['released'].year}"
    type_names = {1: "Radiology and other images",
                  2: "Slide microscopy (pathology)",
                  3: "Annotations, segmentations and other derived data"}

    out = [
        SECTION_HEADING,
        "",
        f"IDC data release **v{v}** ({released}) contains:",
        "",
        f"* **{num(s['collections'])}** collections and "
        f"**{num(s['analysis_results'])}** analysis results",
        f"* **{num(s['patients'])}** patients, **{num(s['studies'])}** studies, "
        f"**{num(s['series'])}** series and **{s['files'] / 1e6:.1f} million** files",
        f"* **{tb(s['tb'])}** of data, {s['cc_by_pct']:.0f}% of it under a CC BY "
        "license that allows commercial use "
        "(see [Licensing and attribution](data/licensing.md))",
        "",
        "| Data type | Collections | Patients | Size |",
        "| --- | ---: | ---: | ---: |",
    ]
    for t, cols, patients, size in s["by_type"]:
        out.append(f"| {type_names[t]} | {num(cols)} | {num(patients)} | {tb(size)} |")
    out += [
        "",
        "A collection or a patient can have data of more than one type, so the "
        "rows add up to more than the totals above.",
        "",
        "```mermaid",
        mermaid_init({f"pie{i}": TYPE_COLORS[t]
                      for i, (t, *_) in enumerate(s["by_type"], 1)}),
        "pie showData",
        "    title Data in IDC by type (TB)",
    ]
    # Mermaid colors slices in the order given, so keep the type order.
    for t, _, _, size in s["by_type"]:
        out.append(f'    "{type_names[t]}" : {size:.1f}')
    out += ["```", ""]

    labels = ", ".join(f'"{MODALITY_NAMES.get(m, m)}"' for m, _ in s["by_modality"])
    values = ", ".join(str(n) for _, n in s["by_modality"])
    out += [
        "```mermaid",
        mermaid_init({"xyChart": {"plotColorPalette": SERIES_COLOR}}),
        "xychart-beta horizontal",
        '    title "Patients with each kind of data (top 10 DICOM modalities)"',
        f"    x-axis [{labels}]",
        f'    y-axis "Patients" 0 --> {axis_max(max(n for _, n in s["by_modality"]))}',
        f"    bar [{values}]",
        "```",
        "",
    ]

    versions = ", ".join(f'"v{ver}"' for ver, _ in s["growth"])
    sizes = ", ".join(f"{size:.1f}" for _, size in s["growth"])
    out += [
        "```mermaid",
        mermaid_init({"xyChart": {"plotColorPalette": SERIES_COLOR}}),
        "xychart-beta",
        '    title "Size of the current data by the release that added it (TB, cumulative)"',
        f"    x-axis [{versions}]",
        f'    y-axis "TB" 0 --> {axis_max(s["growth"][-1][1])}',
        f"    line [{sizes}]",
        "```",
        "",
    ]

    new = []
    if s["new_collections"]:
        new.append(f"* {plural(len(s['new_collections']), 'new collection')}: "
                   f"{listing(s['new_collections'])}")
    if s["new_analysis_results"]:
        new.append(f"* {plural(len(s['new_analysis_results']), 'new analysis result')}: "
                   f"{listing(s['new_analysis_results'])}")
    if s["updated_collections"]:
        new.append(f"* {plural(s['updated_collections'], 'existing collection')} "
                   "with new or revised series")
    if new:
        out += [f"**New in v{v}** (details in the "
                "[data release notes](data/data-release-notes.md)):", ""] + new + [""]

    out += ["_This section is updated automatically for each IDC data release._", ""]
    return "\n".join(out)


def replace_section(text: str, section: str) -> str:
    lines = text.split("\n")
    try:
        start = next(i for i, line in enumerate(lines)
                     if line.rstrip() == SECTION_HEADING)
    except StopIteration:
        sys.exit(f'error: heading "{SECTION_HEADING}" not found in README.md')
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[:start] + section.split("\n") + lines[end:])


def floor5(x: float) -> int:
    return int(x // 5 * 5)


def update_highlights(text: str, s: dict) -> str:
    """Refresh the rounded-down figures quoted in the Highlights list."""
    patterns = [
        (r"(\*\*>)\d+( TB of data\*\*)", floor5(s["tb"])),
        (r"(: >)\d+(% of the data in IDC is covered by the permissive CC-BY license)",
         floor5(s["cc_by_pct"])),
    ]
    for pattern, value in patterns:
        text, n = re.subn(pattern, rf"\g<1>{value}\g<2>", text)
        if n != 1:
            # Someone reworded the bullet: leave it, but make it visible in CI.
            print(f"::warning::Highlights pattern matched {n} times, not updated: "
                  f"{pattern}")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    args = parser.parse_args()

    con = connect(args.data_dir)
    stats = collect(con)
    # Version of idc-index-data the files come from, as embedded at release.
    row = con.execute(
        "SELECT decode(value) FROM parquet_kv_metadata(?)"
        " WHERE decode(key) = 'idc_index_data_version'",
        [str(args.data_dir / "idc_index.parquet")]).fetchone()
    data_version = row[0].split("-")[0] if row else "unknown"
    text = args.readme.read_text(encoding="utf-8")
    new_text = update_highlights(replace_section(text, render(stats)), stats)
    args.readme.write_text(new_text, encoding="utf-8")

    print(f"IDC v{stats['version']} (idc-index-data {data_version}): README.md "
          f"{'updated' if new_text != text else 'unchanged'}")
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"idc_version={stats['version']}\n")
            f.write(f"index_data_version={data_version}\n")


if __name__ == "__main__":
    main()
