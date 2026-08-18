"""carbon_footprint.schemas -- Schema Before Analysis (PROJECT.md Section 4, mirroring
negawatt-bridge-med-ai's own schemas.py convention).

This project produces one output dataset (notebook 01's results table). Its schema is defined
here, not inferred informally from whatever the notebook happens to produce, and is validated
before that dataset is written to data/processed/.
"""

from __future__ import annotations

from typing import Any

import polars as pl

# A schema entry is (column_name, polars_dtype, unit, allowed_range_or_None).
SchemaEntry = tuple[str, type[pl.DataType], str, tuple[float | None, float | None] | None]

# ---------------------------------------------------------------------------
# 01_carbon_footprint_results.parquet -- one row per efficiency-measures scenario
# (hybrid | ceiling), ANNUAL-ENERGY basis (2026-08-13 methodology correction -- replaces the
# original freed_kw/peak-headroom basis, kept only as a printed, non-persisted comparison in the
# notebook itself). Deterministic central case per scenario -- no percentile spread exists for
# this basis (see config.EXTERNAL_NEGAWATT_RECONSTRUCTED_ANNUAL_KWH_BY_MEASURE_CENTRAL).
# ---------------------------------------------------------------------------
CARBON_RESULTS_SCHEMA: list[SchemaEntry] = [
    ("scenario", pl.Utf8, "-", None),  # "hybrid" | "ceiling"
    ("annual_energy_kwh_avoided_or_generated", pl.Float64, "kWh/yr", (0.0, None)),
    ("annual_carbon_avoided_kgco2e", pl.Float64, "kgCO2e/yr", (0.0, None)),
    ("ai_load_annual_operational_carbon_kgco2e_central", pl.Float64, "kgCO2e/yr", (0.0, None)),  # utilization factor = 1.0
    ("ai_load_annual_operational_carbon_kgco2e_utilization_low", pl.Float64, "kgCO2e/yr", (0.0, None)),  # factor 0.35
    ("ai_load_annual_operational_carbon_kgco2e_utilization_high", pl.Float64, "kgCO2e/yr", (0.0, None)),  # factor 0.52
    ("gpu_embodied_carbon_kgco2e_imaging", pl.Float64, "kgCO2e", (0.0, None)),  # one-time, 4 nodes
    ("gpu_embodied_carbon_kgco2e_ambient", pl.Float64, "kgCO2e", (0.0, None)),  # one-time, 4 GPUs central case -- gap closed 2026-08-13
    ("gpu_embodied_carbon_kgco2e_total", pl.Float64, "kgCO2e", (0.0, None)),
    ("embodied_carbon_payback_days", pl.Float64, "days", (0.0, None)),
    ("net_annual_carbon_position_kgco2e_central", pl.Float64, "kgCO2e/yr", (None, None)),
    ("net_annual_carbon_position_kgco2e_utilization_low", pl.Float64, "kgCO2e/yr", (None, None)),
    ("net_annual_carbon_position_kgco2e_utilization_high", pl.Float64, "kgCO2e/yr", (None, None)),
]


def validate_schema(df: pl.DataFrame, schema: list[SchemaEntry], name: str = "dataset") -> bool:
    """Assert that ``df`` satisfies ``schema``. Fail loudly -- no silent passes.

    Checks column presence and dtype only, matching negawatt-bridge-med-ai's own convention:
    range checks are the caller's responsibility via explicit asserts on the actual data.
    """
    missing = [col for col, _, _, _ in schema if col not in df.columns]
    assert not missing, f"{name}: missing required column(s) {missing}"

    for col, dtype, _unit, _rng in schema:
        actual = df.schema[col]
        assert actual == dtype, (
            f"{name}: column '{col}' has dtype {actual}, expected {dtype}"
        )

    return True


def schema_as_markdown_table(schema: list[SchemaEntry], name: str) -> str:
    """Render a schema as a Markdown table (README traceability appendix)."""
    lines = [f"### {name}", "", "| column | dtype | unit | allowed range |", "|---|---|---|---|"]
    for col, dtype, unit, rng in schema:
        rng_str = "-" if rng is None else f"[{rng[0]}, {rng[1]}]"
        lines.append(f"| `{col}` | `{dtype.__name__}` | {unit} | {rng_str} |")
    return "\n".join(lines)
