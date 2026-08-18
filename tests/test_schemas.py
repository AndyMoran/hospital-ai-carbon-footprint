"""Config and schema self-checks -- run before any headline number is treated as reproducible
(PROJECT.md Section 4). Mirrors negawatt-bridge-med-ai's own tests/test_schemas.py convention.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import polars as pl

from carbon_footprint import config, schemas


def test_uk_grid_carbon_intensity_positive():
    assert config.UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2026 > 0
    assert config.UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2025 > 0
    # 2026 figure is a real decrease from 2025, not a typo the wrong way round
    assert config.UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2026 < config.UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2025


def test_gpu_embodied_carbon_consistent():
    # Per-GPU figure should be the baseboard figure divided by 8 (HGX H100 = 8-GPU board)
    assert config.GPU_HGX_H100_EMBODIED_CARBON_PER_GPU_KG_CO2E == config.GPU_HGX_H100_BASEBOARD_EMBODIED_CARBON_KG_CO2E / 8


def test_solar_embodied_carbon_ranges_ordered():
    lo, hi = config.SOLAR_EMBODIED_CARBON_KG_CO2E_PER_KWP_RANGE
    assert lo < hi
    lo_kwh, hi_kwh = config.SOLAR_EMBODIED_CARBON_GCO2E_PER_KWH_UK_RANGE
    assert lo_kwh < hi_kwh


def test_solar_generation_yield_range_ordered():
    lo, hi = config.UK_SOLAR_GENERATION_YIELD_KWH_PER_KWP_RANGE
    assert lo < hi


def test_external_negawatt_freed_kw_percentiles_ordered():
    for scenario in (config.EXTERNAL_NEGAWATT_FREED_KW_HYBRID, config.EXTERNAL_NEGAWATT_FREED_KW_CEILING):
        assert scenario["p10"] < scenario["p50"] < scenario["p90"]


def test_external_negawatt_imaging_node_count_positive_int():
    assert isinstance(config.EXTERNAL_NEGAWATT_IMAGING_NODE_COUNT, int)
    assert config.EXTERNAL_NEGAWATT_IMAGING_NODE_COUNT > 0


def test_carbon_results_schema_accepts_well_formed_frame():
    df = pl.DataFrame(
        {
            "scenario": ["hybrid"],
            "annual_energy_kwh_avoided_or_generated": [1_058_026.16],
            "annual_carbon_avoided_kgco2e": [138601.43],
            "ai_load_annual_operational_carbon_kgco2e_central": [52673.0],
            "ai_load_annual_operational_carbon_kgco2e_utilization_low": [18435.55],
            "ai_load_annual_operational_carbon_kgco2e_utilization_high": [27389.96],
            "gpu_embodied_carbon_kgco2e_imaging": [5248.0],
            "gpu_embodied_carbon_kgco2e_ambient": [656.0],
            "gpu_embodied_carbon_kgco2e_total": [5904.0],
            "embodied_carbon_payback_days": [15.5],
            "net_annual_carbon_position_kgco2e_central": [85928.43],
            "net_annual_carbon_position_kgco2e_utilization_low": [120165.88],
            "net_annual_carbon_position_kgco2e_utilization_high": [111211.47],
        }
    )
    assert schemas.validate_schema(df, schemas.CARBON_RESULTS_SCHEMA, name="test_frame")
