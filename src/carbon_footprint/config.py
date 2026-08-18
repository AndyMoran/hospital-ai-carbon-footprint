"""carbon_footprint.config -- Configuration, Not Magic Numbers.

Same convention as negawatt-bridge-med-ai's src/negawatt/config.py (see PROJECT.md Section 3):
every material assumption lives here, named and tagged with its evidentiary status --

    GROUNDED        named source, independently verified against primary text
    PROVISIONAL     a working number, not yet cited -- must not be treated as a citation
    DELIBERATE      a scoping choice, not an evidence gap
    FORWARD-LOOKING  a dependency on someone else's future decision
    OMITTED         not modelled at all -- must stay visible, never silently assumed away

No number moves to GROUNDED without a citation recorded in citations.md. This file was built
2026-08-12 from a single research pass -- see citations.md for full sourcing and the specific
primary documents fetched and read for each entry below.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# UK grid carbon intensity (PROJECT.md Section 5, operational carbon)
# ---------------------------------------------------------------------------

UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2026: float = 0.131
"""GROUNDED, with one flagged caveat -- Department for Energy Security and Net Zero (DESNZ) 2026
Government GHG Conversion Factors for Company Reporting, published 11 June 2026 (location-based
Scope 2 UK electricity factor, all-scopes). This is the official figure used for UK statutory
carbon reporting (SECR) and Scope 2 accounting.

CAVEAT: this project's fetch of the primary methodology "major changes" report
(2026-GHG-conversion-factors-major-changes-report.pdf) directly confirmed a -26% change in the
UK Electricity factor vs 2025, and independently cross-checked the arithmetic (0.177 x 0.74 =
0.131) against multiple secondary carbon-accounting-industry summaries (Circular Ecology, Acclaro
Advisory, Energy Managers Association) that agree on this figure -- but the literal "0.131" value
was not read directly from the primary spreadsheet's cells (a .xlsx, not fetchable as text in
this research pass). Treat as high-confidence GROUNDED, not yet at the same bar as
negawatt-bridge-med-ai's DNO-tender-notice citations (which were read as literal primary-source
quotes) -- a follow-up should open the actual xlsx and confirm the cell value before this figure
is used in a headline claim. See citations.md."""

UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2025: float = 0.177
"""GROUNDED -- DESNZ 2025 Government GHG Conversion Factors (the prior year's equivalent figure,
same source family as above), carried here for trend context and as the basis for the arithmetic
cross-check on the 2026 figure's -26% stated change. See citations.md."""

UK_GRID_LIVE_INTENSITY_CONTEXT_NOTE: str = (
    "Live, real-time UK grid carbon intensity (National Grid ESO / NESO official Carbon Intensity "
    "API, api.carbonintensity.org.uk) read 83 gCO2/kWh actual (80 gCO2/kWh forecast, 'low' index) "
    "for 2026-08-12 08:00-08:30 UTC -- a single summer daytime snapshot, not a stable constant, "
    "and NOT used as this project's operational-carbon figure (that role is "
    "UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2026 above, an annual-average statutory factor). "
    "Recorded here only to make the difference between 'headline annual-average factor' and "
    "'live half-hourly reading' explicit -- the two differ by roughly 1.6x at this snapshot "
    "(83 gCO2/kWh live vs 131 gCO2/kWh annual-average), illustrating why a single live reading "
    "must never be substituted for the annual figure in a carbon claim."
)
"""DELIBERATE -- qualitative context only, not a numeric input to any calculation. See
citations.md for the live API source."""

# ---------------------------------------------------------------------------
# AI-compute hardware embodied carbon (PROJECT.md Section 5, embodied carbon)
# ---------------------------------------------------------------------------

GPU_HGX_H100_BASEBOARD_EMBODIED_CARBON_KG_CO2E: float = 1312.0
"""GROUNDED -- NVIDIA's own Product Carbon Footprint (PCF) disclosure for the HGX H100 baseboard
(8x H100 SXM GPUs), cradle-to-gate (raw material extraction through final assembly, EXCLUDING
use-phase and end-of-life emissions). ISO 14067:2018-conformant, aligned to ISO 14040/14044 LCA
standards, third-party reviewed by WSP. Built from primary supplier data (>92% of product weight
by mass) combined with imec's net.zero fabrication tool, ecoinvent 3.10, and Sphera LCA databases
(Professional Database 2024, Extension Database XI: Electronics 2024). Source: NVIDIA, "PCF
Summary for NVIDIA HGX H100," https://images.nvidia.com/aem-dam/Solutions/documents/HGX-H100-PCF-
Summary.pdf, document ref 4117701, JUL 25. See citations.md for the full component breakdown.

SCOPE CAVEAT, important: this figure is for the HGX H100 baseboard ONLY (the 8-GPU compute board
itself) -- it is NOT the same product as the DGX H100 appliance referenced in
negawatt-bridge-med-ai's config.GPU_NODE_POWER_KW['dgx_h100'] (a full server built around this
baseboard, including chassis, power supplies, storage, networking, and additional cooling
infrastructure not covered by this PCF). This figure almost certainly UNDERSTATES a full DGX
H100 server's total embodied carbon. Do not treat this as a full-system figure without an
explicit, flagged adjustment."""

GPU_HGX_H100_EMBODIED_CARBON_PER_GPU_KG_CO2E: float = 164.0
"""GROUNDED (derived) -- GPU_HGX_H100_BASEBOARD_EMBODIED_CARBON_KG_CO2E / 8 GPUs = 1312 / 8 =
164 kg CO2e per H100 GPU card, on the same cradle-to-gate, baseboard-scope basis and caveat as
above. A simple division, not an independently sourced per-GPU figure -- carries the same scope
caveat (baseboard only, not full server)."""

# ---------------------------------------------------------------------------
# Solar PV embodied carbon (PROJECT.md Section 5, embodied carbon)
# ---------------------------------------------------------------------------

SOLAR_EMBODIED_CARBON_KG_CO2E_PER_KWP_RANGE: tuple[float, float] = (500.0, 615.0)
"""GROUNDED, two independently converging modern sources -- Louwen et al. (2016), "Reassessment
of net energy production after 40 years of PV development" (peer-reviewed), estimates 2020
embodied carbon for monocrystalline PV at ~615 kg CO2e/kWp (76% lower than the still-commonly-
cited but decade-out-of-date 2,560 kg CO2e/kWp figure). Independently, First Solar's Global
Sustainability Director is reported stating a typical value of 500-600 kg CO2e/kWp for
monocrystalline silicon. Both cited via Etude (UK Passivhaus/sustainability engineering
consultancy), "The (low) embodied carbon of solar PV," https://etude.co.uk/how-we-work/low-
embodied-carbon-of-pv/. See citations.md -- REJECT the older 2,560 kg CO2e/kWp figure (e.g. as
cited in Circular Ecology's own solar PV page, which explicitly flags itself as "over 4 years
old and due for review") if encountered elsewhere; it is superseded."""

SOLAR_EMBODIED_CARBON_GCO2E_PER_KWH_UK_RANGE: tuple[float, float] = (20.0, 34.0)
"""GROUNDED -- Etude's UK-adjusted operational-equivalent embodied-carbon figure (converts the
per-kWp figure above into embodied gCO2e per kWh actually generated, accounting for UK solar
yield), central estimate 27 gCO2e/kWh for a representative London-sited reference system.
Range reflects UK site variation: lower bound (20 gCO2e/kWh) = south-facing, Penzance, 0.5%
annual degradation, microinverters; upper bound (34 gCO2e/kWh) = east/west-facing, Aberdeen,
0.54% degradation, central inverter. Source: as above (Etude). See citations.md.

SCOPE CAVEAT, important: this figure is for a TYPICAL/representative PV installation, not
specifically a carport-mounted system. negawatt-bridge-med-ai's TIER2_SOLAR_CARPORT_KWP_RANGE is
a carport (an elevated ground-mount structure) -- prior research (within that project's own
citations trail) found ground-mount systems carry meaningfully higher embodied energy per kWp
than rooftop, largely driven by the racking/mounting structure (~51% of embodied energy for
free-field ground-mount vs ~30% for rooftop). This range should therefore be treated as a
DELIBERATE lower-bound-anchored placeholder when applied specifically to a carport, not a
carport-matched citation -- flagged as an open item in PROJECT.md Section 6."""

# ---------------------------------------------------------------------------
# NHS net-zero procurement policy (PROJECT.md Section 5, policy fit)
# ---------------------------------------------------------------------------

NHS_NET_ZERO_PROCUREMENT_CRP_THRESHOLD_GBP_PER_YEAR: float = 5_000_000.0
"""GROUNDED -- direct from primary source. NHS England requires a full Carbon Reduction Plan
(CRP) for all new contracts of GBP 5 million per annum or more (including VAT since 24 February
2025), and for all new frameworks/dynamic markets irrespective of value. Below this threshold
(and above the relevant published procurement threshold), a lighter-weight Net Zero Commitment
(NZC) is required instead. Source: NHS England, "Carbon reduction plan and net zero commitment
requirements for the procurement of NHS goods, services and works," Version 3, published
14 February 2023, last updated 11 December 2025, https://www.england.nhs.uk/long-read/carbon-
reduction-plan-requirements-for-the-procurement-of-nhs-goods-services-and-works/. Publication
reference PRN00711. Aligns with UK government Procurement Policy Note 006 (PPN 006, formerly
PPN 06/21). See citations.md."""

NHS_NET_ZERO_TARGET_YEAR_MINIMUM: int = 2050
"""GROUNDED -- minimum net zero target year a supplier's Carbon Reduction Plan or Net Zero
Commitment must state, per the same primary source as above. Suppliers are "encouraged" to set
an earlier target of 2045, but 2050 meets the minimum requirement. Applies to UK operations as a
minimum geographical boundary (a global boundary also satisfies the requirement)."""

NHS_NET_ZERO_PROCUREMENT_REQUIRED_SCOPE3_CATEGORIES: tuple[str, ...] = (
    "upstream transportation and distribution",
    "waste generated in operations",
    "business travel",
    "employee commuting",
    "downstream transportation and distribution",
)
"""GROUNDED -- the five GHG Protocol Scope 3 categories a Carbon Reduction Plan must report as a
minimum (in addition to full Scope 1 and Scope 2), per the same primary NHS England source as
above -- direct quote, not paraphrased. A supplier CRP must also: confirm net zero commitment,
report in CO2e for all seven Kyoto Protocol gases, set out environmental management measures
actually applicable to contract performance, be board-approved (or director-approved if no
board), be published on the supplier's own website, and be updated at least annually."""

NHS_NET_ZERO_PROCUREMENT_SOCIAL_VALUE_WEIGHTING_MINIMUM: float = 0.10
"""GROUNDED -- minimum 10% weighting on net zero and social value required in NHS procurements,
in place since April 2022, additional to (not instead of) the CRP/NZC requirement above. Source
as above."""

# ---------------------------------------------------------------------------
# External inputs -- frozen citations from negawatt-bridge-med-ai (NOT shared config)
# ---------------------------------------------------------------------------
# These are re-cited, not recomputed. If negawatt-bridge-med-ai's own figures change in a future
# session, these must be manually re-synced -- there is no live link between the two projects'
# config files, by design (PROJECT.md Section 1).

EXTERNAL_NEGAWATT_FREED_KW_P50: float = 34.1
"""EXTERNAL CITATION, frozen 2026-08-12 -- negawatt-bridge-med-ai's headline Monte Carlo freed-
capacity result (combined AI footprint, non-essential busbar, hybrid measures scenario, P50),
per that project's README.md traceability table. Full P10/P50/P90: 24.7 / 34.1 / 45.7 kW. Not
recomputed here -- cited as-is from the frozen parent project."""

EXTERNAL_NEGAWATT_AI_LOAD_CENTRAL_CASE_KW: float = 45.9
"""EXTERNAL CITATION, frozen 2026-08-12 -- negawatt-bridge-med-ai's central-case combined AI
compute load (imaging + ambient documentation provisioning floors), per that project's
README.md. Not recomputed here."""

EXTERNAL_NEGAWATT_GPU_NODE_POWER_KW_DGX_H100: float = 10.2
"""EXTERNAL CITATION, frozen 2026-08-12 -- negawatt-bridge-med-ai's config.GPU_NODE_POWER_KW
['dgx_h100'], the per-node power draw used to size the imaging AI-load series in that project.
Carried here to eventually connect an operational-power figure to this project's embodied-carbon
figures (GPU_HGX_H100_BASEBOARD_EMBODIED_CARBON_KG_CO2E above) -- note the DGX/HGX product
naming distinction flagged there; this is not yet a matched pair (DGX H100 the appliance vs HGX
H100 the baseboard PCF was measured on)."""

EXTERNAL_NEGAWATT_FREED_KW_HYBRID: dict[str, float] = {"p10": 24.7, "p50": 34.1, "p90": 45.7}
"""EXTERNAL CITATION, frozen 2026-08-12 -- full P10/P50/P90 for negawatt-bridge-med-ai's hybrid
(realistic) efficiency-measures scenario, combined AI footprint, non-essential busbar. Per that
project's README.md traceability table and REVIEW_GUIDE.md Section 3. Added alongside the
existing EXTERNAL_NEGAWATT_FREED_KW_P50 (kept for backward reference within this file) because
the first carbon calculation needs the full uncertainty band, not just the point estimate, to
match the parent project's own convention of never reporting P50 alone."""

EXTERNAL_NEGAWATT_FREED_KW_CEILING: dict[str, float] = {"p10": 32.5, "p50": 46.5, "p90": 64.3}
"""EXTERNAL CITATION, frozen 2026-08-12 -- full P10/P50/P90 for negawatt-bridge-med-ai's ceiling
(best-case) efficiency-measures scenario, same busbar/workload as above. Per that project's
REVIEW_GUIDE.md Section 3. Carried alongside the hybrid figures so this project can show both
scenarios side by side, matching the parent project's own reporting convention."""

EXTERNAL_NEGAWATT_IMAGING_NODE_COUNT: int = 4
"""EXTERNAL CITATION, frozen 2026-08-12 -- negawatt-bridge-med-ai's own derived node count for
the IMAGING workload component only (the dominant piece of the 45.9 kW combined AI-load figure):
`generous_nodes = round(GPU_RACK_POWER_KW_RANGE[1] / GPU_NODE_POWER_KW['dgx_h100']) = round(40 /
10.2) = 4`, i.e. 4 x 10.2 kW = 40.8 kW = that project's central_avg_kw for imaging. Used here to
size an embodied-carbon figure for the AI compute hardware deployment.

SCOPE GAP, disclosed not silently patched: this covers the IMAGING component only. The smaller
ambient-documentation component (~5.1 kW of the 45.9 kW combined figure, per
negawatt-bridge-med-ai's config.LLM_SERVING_GPU_COUNT_RANGE = 2-8 individual GPUs, not whole
nodes) is NOT included in any embodied-carbon figure in this project -- its hardware is sized in
individual GPUs sharing infrastructure, not whole baseboards, and no attempt has been made here to
approximate that into a node-equivalent figure. Any embodied-carbon total in this project's
calculations should be read as an IMAGING-only figure, understating the full combined AI
footprint's true embodied-carbon cost."""

EXTERNAL_NEGAWATT_AMBIENT_GPU_COUNT_RANGE: tuple[int, int] = (2, 8)
"""EXTERNAL CITATION, frozen 2026-08-13 -- negawatt-bridge-med-ai's config.LLM_SERVING_GPU_COUNT_
RANGE, the ambient-documentation (on-prem LLM-serving) workload's GPU count range: "2 GPUs covers
a single model instance at acceptable latency; up to 8 covers multiple models/fine-tunes,
load-balanced serving, and redundancy/burst capacity." Central case 4 (that project's notebook 02,
`gpu_count_central = 4`, "a DELIBERATE reasoned middle: redundancy + burst capacity, not min or
max"). Individual GPUs, not whole nodes/baseboards -- see the scope note on
EXTERNAL_NEGAWATT_IMAGING_NODE_COUNT above for why this was previously left out of the
embodied-carbon calculation entirely.

HARDWARE-MATCH NOTE (2026-08-14, red-team response): an external review questioned whether the
ambient-documentation GPUs are really H100s, noting 5.1 kW / 4 GPUs = 1.275 kW/GPU does not match
H100 SXM bare TDP (~700W). This is not a hardware mismatch -- negawatt's own docstring for this
constant states directly: "Per-GPU power reuses the already-cited GPU_NODE_POWER_KW['dgx_h100']
figure (10.2 kW / 8 GPUs = 1.275 kW/GPU), not a new unsourced hardware assumption." The 1.275
kW/GPU figure is DGX H100 NODE power (10.2 kW, including host CPU/RAM/NVLink/PSU overhead)
divided by 8 GPUs, not bare GPU die TDP -- the same node-level amortization convention used for
GPU_EMBODIED_CARBON_AMBIENT_KG_CO2E_CENTRAL's per-GPU embodied-carbon figure (1,312 kg baseboard
/ 8 = 164 kg/GPU). Power and embodied-carbon treatment are internally consistent, both H100,
both amortized the same way -- not independently verified with a hardware vendor, but not an
unexplained inconsistency either."""

GPU_EMBODIED_CARBON_AMBIENT_KG_CO2E_CENTRAL: float = 656.0
"""DERIVED, GROUNDED (2026-08-13) -- closes the previously-disclosed ambient-documentation
embodied-carbon scope gap. 4 GPUs (EXTERNAL_NEGAWATT_AMBIENT_GPU_COUNT_RANGE central case) x
164.0 kgCO2e/GPU (GPU_HGX_H100_EMBODIED_CARBON_PER_GPU_KG_CO2E, itself HGX_H100 baseboard PCF /
8) = 656.0 kgCO2e. Same hardware family and same underlying PCF as the imaging component -- a
defensible reuse, not a new citation, since negawatt's own ambient-documentation sizing already
reuses the same GPU_NODE_POWER_KW['dgx_h100'] figure divided by 8 for its per-GPU power draw
(same logic applied here to embodied carbon instead of power). Range: 2 GPUs x 164 = 328 kgCO2e
(low) to 8 GPUs x 164 = 1,312 kgCO2e (high)."""

GPU_EMBODIED_CARBON_AMBIENT_KG_CO2E_RANGE: tuple[float, float] = (328.0, 1312.0)
"""DERIVED, GROUNDED (2026-08-13) -- low/high bound of GPU_EMBODIED_CARBON_AMBIENT_KG_CO2E_
CENTRAL above, using EXTERNAL_NEGAWATT_AMBIENT_GPU_COUNT_RANGE's own 2-8 GPU bounds."""

# ---------------------------------------------------------------------------
# External inputs -- solar generation yield (needed to convert solar embodied-carbon-per-kWp
# into a payback-period figure; not itself an embodied-carbon citation, kept here rather than
# in the solar section above because it was pulled from the same Etude source already cited there)
# ---------------------------------------------------------------------------

UK_SOLAR_GENERATION_YIELD_KWH_PER_KWP_RANGE: tuple[float, float] = (700.0, 920.0)
"""GROUNDED -- UK solar PV annual generation yield range, both figures read directly from the
same Etude source already cited for solar embodied carbon above (which itself cites the Centre
for Alternative Technology and IEA 2015): "many UK PV systems could be expected to generate
700-900 kWh per kWp" (CAT), and IEA (2015) "estimate the average yield of PV in the UK at optimal
angle in urban areas is 920 kWh per kWp" before annual degradation. Upper bound taken as the IEA
optimal-angle figure (920), lower bound as CAT's typical-system floor (700) -- a real range across
site conditions, not an invented spread. See citations.md."""

UK_SOLAR_GENERATION_YIELD_KWH_PER_KWP_RECONCILED_RANGE: tuple[float, float] = (750.0, 1050.0)
"""GROUNDED (2026-08-13, reconciliation) -- resolves the ~20% discrepancy flagged between this
project's original Etude-sourced figure (700-920, central 810) and negawatt-bridge-med-ai's own
figure (850-1100, central 975, itself uncited beyond "carried from thermal-counterfactual-gb").
Three independent secondary sources, all describing the MCS Installers Standard Estimation Method
(MCS 024) built on the EU PVGIS Climate-SAF irradiance dataset -- the actual UK industry-standard
methodology, not a one-off estimate -- converge on a general UK average of ~900-950 kWh/kWp/year,
with regional spread from ~750 kWh/kWp (Edinburgh / northern Scotland) to ~1,050-1,091 kWh/kWp
(south coast / Land's End). This sits BETWEEN the two original figures but noticeably closer to
negawatt's higher range than to this project's own original Etude figure -- suggesting the Etude
figure (a single "reference system," not explicitly UK-regional-averaged) was a conservative
lower-end estimate, not a central one. None of the three sources is itself the primary MCS 024
methodology document or a direct PVGIS data pull (not fetched this session) -- treat as
well-corroborated secondary consensus, one tier below a primary-document citation. THIS range,
not either of the two originals, should be used going forward for UK solar generation-yield
calculations in this project. See citations.md.

BREAK-EVEN YIELD (2026-08-14, red-team response, with a correction): what UK solar yield would
push the embodied-carbon payback period out to 25 years (roughly the low end of a typical PV
system lifetime)? payback_years = embodied_kgco2e_per_kwp / (yield_kwh_per_kwp_yr x grid_
intensity), solved for yield at payback=25: yield = 557.5 / (25 x 0.131) = 170.2 kWh/kWp/yr. (An
external red-team review of this project computed 210 kWh/kWp/yr via a formula that included a
spurious extra multiplication by the yield midpoint itself -- corrected here; the conclusion is
unaffected either way.) 170.2 kWh/kWp/yr is far below even the lowest plausible UK figure found
in this project's own research (700, the original Etude lower bound, itself likely conservative)
-- the solar payback conclusion is robust to yield being wrong by a very wide margin, not just the
reconciled range's own span."""

EXTERNAL_NEGAWATT_SOLAR_CARPORT_KWP_RANGE: tuple[float, float] = (300.0, 1100.0)
"""EXTERNAL CITATION, frozen 2026-08-12 -- negawatt-bridge-med-ai's config.TIER2_SOLAR_CARPORT_
KWP_RANGE, the Tier 2 solar carport capacity range used in that project's intervention library
(upper bound GROUNDED to Eastbourne District General Hospital's real 1.1 MWp installation; lower
bound a DELIBERATE scaled-down assumption). Cited here, not recomputed, to size a solar
embodied-carbon payback calculation against a realistic carport size rather than an arbitrary
one kWp."""

# ---------------------------------------------------------------------------
# External inputs -- annual-ENERGY basis for carbon accounting (PROVISIONAL pending real-code
# verification -- 2026-08-13 methodology correction). notebook 01's original avoided-carbon
# calculation used negawatt's `freed_kw` (a PEAK-HOUR headroom figure -- the right metric for
# "does DNO connection capacity exist," the wrong metric for "how much carbon was avoided this
# year"). Solar generates near-zero at the site's worst (likely winter-evening) peak hour but
# contributes heavily to ANNUAL energy -- so freed_kw understates annual avoided carbon by
# roughly 5x in the central-case reconstruction below. These constants replace freed_kw as the
# carbon-accounting basis. Traced by hand from negawatt-bridge-med-ai's own notebook 01/03/04
# source code (all deterministic central-case formulas, no Monte Carlo involved at this stage --
# see each docstring for the exact formula traced). NOT YET independently confirmed against a
# real notebook execution -- Task #44, in progress. Upgrade to GROUNDED once the user has run the
# verification snippet and pasted matching output.
# ---------------------------------------------------------------------------

EXTERNAL_NEGAWATT_HOSPITAL_ANNUAL_ELECTRICITY_KWH_RANGE: tuple[float, float] = (1_073_515.25, 4_955_328.0)
"""EXTERNAL CITATION, frozen 2026-08-13, PROVISIONAL pending verification -- negawatt-bridge-med-
ai notebook 01's own bottom-up annual electricity estimate: `gia_{low,high} x eui_{low,high} x
electricity_share`, using config.NHS_ACUTE_SITE_GIA_M2_RANGE, config.NHS_ACUTE_TOTAL_EUI_KWH_
PER_M2_RANGE, and config.NHS_ELECTRICITY_SHARE_OF_TOTAL_ENERGY (all already GROUNDED in that
project). Central case (midpoint of these two, matching notebook 01's own `central_annual_kwh`
convention) = 3,014,421.6 kWh/yr -- this is the basis hospital_load_kw is calibrated to."""

EXTERNAL_NEGAWATT_TIER1_PEAK_SHAVING_FRACTION_RANGE: tuple[float, float] = (0.10, 0.25)
"""EXTERNAL CITATION, frozen 2026-08-13, PROVISIONAL pending verification -- negawatt-bridge-med-
ai's config.TIER1_PEAK_SHAVING_FRACTION_RANGE (LED/BMS), applied in that project's notebook 03 as
a flat fraction of hospital_load_kw at every hour (`tier1_power_impact_kw = -fraction x
hospital_load_kw`). Central case 17.5%. Note the name says "peak shaving" but the actual code
applies this fraction at ALL hours uniformly, not just at peak -- so it is equally valid as an
annual-energy-saving fraction, not only a peak-hour one."""

EXTERNAL_NEGAWATT_TIER2_VSD_SAVINGS_FRACTION_RANGE: tuple[float, float] = (0.05, 0.15)
"""EXTERNAL CITATION, frozen 2026-08-13, PROVISIONAL pending verification -- negawatt-bridge-med-
ai's config.TIER2_VSD_PLANT_SAVINGS_FRACTION_RANGE, same flat-fraction-of-hospital-load treatment
as Tier 1 above. Central case 10%. That project's own docstring flags this as PROVISIONAL, not
cited this session there either -- inherits that status here, not upgraded."""

EXTERNAL_NEGAWATT_SOLAR_SPECIFIC_YIELD_KWH_PER_KWP_RANGE: tuple[float, float] = (850.0, 1100.0)
"""EXTERNAL CITATION, frozen 2026-08-13, PROVISIONAL pending verification -- negawatt-bridge-med-
ai's config.SOLAR_SPECIFIC_YIELD_KWH_PER_KWP_RANGE, used INSIDE that project's own solar-
generation-sizing formula (`target_annual_kwh = kwp_central x yield_central`).

DISCREPANCY, flagged not silently reconciled: this range (850-1100 kWh/kWp/yr, central 975) is
HIGHER than this project's own UK_SOLAR_GENERATION_YIELD_KWH_PER_KWP_RANGE above (700-920,
central 810), sourced independently from Etude/CAT/IEA. negawatt's own docstring says this figure
was "carried from thermal-counterfactual-gb's own citations.md" -- a THIRD project's citation,
not independently verified here or evidently in negawatt itself. Do not silently pick one; when
this figure is used to reconstruct negawatt's OWN solar generation total (as below), use
negawatt's own value (850-1100) for internal consistency with its own carport-sizing code -- but
flag the ~20% discrepancy with this project's independently-sourced figure as a real, unresolved
question about which yield estimate is more defensible."""

EXTERNAL_NEGAWATT_SCENARIO_MEASURES_FRACTION: dict[str, float] = {"baseline": 0.0, "ceiling": 1.0, "hybrid": 0.7}
"""EXTERNAL CITATION, frozen 2026-08-13 -- negawatt-bridge-med-ai notebook 04's
`SCENARIO_MEASURES_FRACTION` dict. "hybrid" and "ceiling" are NOT independently-computed
scenarios -- both apply this fraction to the SAME central-case Tier1+VSD+Solar effect built once
in notebook 03. hybrid=0.7 is a DELIBERATE, uncited phased-rollout assumption (that project's own
docstring says so explicitly). Reused here so this project's hybrid/ceiling split is defined
identically to negawatt's, rather than inventing a different split."""

EXTERNAL_NEGAWATT_RECONSTRUCTED_ANNUAL_KWH_BY_MEASURE_CENTRAL: dict[str, float] = {
    "led_bms": 527_523.784375,
    "vsd_plant": 301_442.1625,
    "solar_carport": 682_500.0,
}
"""GROUNDED (2026-08-13, verified) -- confirmed by running `intervention_df.group_by('measure').
agg(power_impact_kw.sum())` against the real written `03_intervention_library.parquet`. Matches
the hand-reconstruction to the decimal. NOTE the sign convention inherited directly from
negawatt's own schema: `power_impact_kw` stores savings (led_bms, vsd_plant) as NEGATIVE and
generation (solar_carport) as POSITIVE -- the values above are stored with that same sign, so a
naive `.sum()` across all three WILL cancel rather than combine (confirmed the hard way: the raw
verification run printed -146,466 kWh/yr before this was caught). The correct combined annual
energy impact, using negawatt notebook 04's own sign transformation (`-tier1 - vsd + solar`,
i.e. flip the two savings terms positive before summing) is:

    EXTERNAL_NEGAWATT_RECONSTRUCTED_ANNUAL_KWH_TOTAL_CENTRAL = 1_511_465.946875 kWh/yr

roughly 5x EXTERNAL_NEGAWATT_FREED_KW_HYBRID['p50'] x 8760h (298,716 kWh/yr-equivalent), which is
the methodological gap this reconstruction exists to fix. This figure, not freed_kw, is the basis
for notebook 01's annual-carbon-avoided calculation from 2026-08-13 onward (Task #46)."""

HYBRID_SCENARIO_STRESS_LOW_NET_POSITION_KGCO2E: float = -14_523.3
"""DERIVED (2026-08-14, red-team correction) -- the illustrative stress bound's hybrid-scenario
figure, correctly discounted by EXTERNAL_NEGAWATT_SCENARIO_MEASURES_FRACTION['hybrid'] (0.7)
before comparison, which an external red-team review of this project initially got wrong (it
applied the ceiling/full-effect stress-low figure, 416,027 kWh/yr, to the hybrid row too, and
reported a false-reassuring +1,826 kgCO2e). Correct: 416,027.2875 kWh/yr x 0.7 x
UK_GRID_CARBON_INTENSITY_KGCO2E_PER_KWH_2026 (0.131) = 38,149.7 kgCO2e avoided, against the AI
load's 52,673.0 kgCO2e -- a net deficit of -14,523.3 kgCO2e. This is NOT a new finding -- it was
first identified and quoted to the user in this project's own conversation before the red-team
review took place -- but it means the pessimistic tail of the STRESS bound (not the central case,
which is solidly positive) genuinely does not survive for the hybrid scenario specifically. The
ceiling scenario's stress-low figure (+1,826.6 kgCO2e) is correctly reported as marginally
positive in both the original notebook and the red-team review."""

EXTERNAL_NEGAWATT_RECONSTRUCTED_ANNUAL_KWH_TOTAL_CENTRAL: float = 1_511_465.946875
"""GROUNDED (2026-08-13, verified) -- see docstring above. Sum of the sign-corrected Tier1+VSD+
Solar annual energy impact: 527,523.784375 + 301,442.1625 + 682,500.0 = 1,511,465.946875 kWh/yr,
the deterministic central case (SCENARIO_MEASURES_FRACTION['ceiling'] = 1.0). Multiply by
EXTERNAL_NEGAWATT_SCENARIO_MEASURES_FRACTION['hybrid'] (0.7) for the hybrid-scenario figure --
NOT a separately-computed number, per negawatt notebook 04's own convention."""

# ---------------------------------------------------------------------------
# AI GPU utilization / execution-idle energy (PROJECT.md Section 5, refinement requested
# 2026-08-13 -- distinguishes WHEN the AI load runs, already modelled in negawatt via its diurnal
# shape, from HOW HARD the hardware works while nominally "on", NOT modelled there -- negawatt's
# central_avg_kw treats provisioned nameplate/TDP power as the average draw during active hours.)
# ---------------------------------------------------------------------------

AI_GPU_EXECUTION_IDLE_ENERGY_FRACTION_ONLINE_SERVING_RANGE: tuple[float, float] = (0.48, 0.65)
"""GROUNDED -- Lei, Fernandez, Kypriotis, Skarlatos, Strubell, Sherry, Vosler, "The Energy Cost of
Execution-Idle in GPU Clusters," arXiv:2604.04745v1 [cs.DC], submitted 6 April 2026 (preprint,
no venue yet). Directly fetched and read.

Central, most-applicable finding for this project's ambient-documentation (on-prem LLM-serving)
workload: "GPUs spend 61% of in-execution time in execution-idle, and 48% of energy is consumed
during those intervals" for online-serving workloads on the paper's 756-GPU academic cluster
(Feb-Mar 2026, six NVIDIA GPU generations, Slurm-managed, exclusive whole-GPU allocation). A
complementary replay of industry-derived serving traces (OpenAI/BurstGPT, Qwen, Azure, on L40S
with vLLM) found execution-idle energy shares of 7-65% depending on trace, with "up to 65% of
total energy use" in the most idle-heavy trace (Azure Code, 76% idle time / 65% idle energy).
Range here (48-65%) spans the paper's own headline academic-cluster figure to its most idle-heavy
industry replay trace -- a genuine range, not a single cherry-picked number.

CAVEAT, stated directly in the paper (Section 2.3) and carried here: "Our dataset comes from an
academic AI cluster rather than a specialized production deployment, so its aggregate utilization
is not meant to represent all industry GPU fleets" -- and the industry replay "uses one model, one
GPU type, and one serving engine, [so] it is not intended to fully characterize the magnitude of
execution-idle across serving deployments." Directionally strong, real, and directly relevant
evidence for on-prem LLM serving (matches AMBIENT_AI_DEPLOYMENT_ASSUMPTION = 'on_prem' in the
parent project) -- not a hospital-specific or vendor-specific measurement."""

AI_GPU_EXECUTION_IDLE_ENERGY_FRACTION_BATCH_INFERENCE_RANGE: tuple[float, float] = (0.06, 0.13)
"""GROUNDED -- same source as above (Lei et al. 2026). "Batch inference ... spend[s] much less
energy and time in the execution-idle state, at 12-13% of time and 6-7% of energy" than online
serving, on the same academic cluster. Provided as a lower-idle comparator, not directly applied
to negawatt's imaging workload here -- see the caveat in the docstring above: imaging inference is
triggered per-scan (100-200 scans/day site-wide) against a continuously-provisioned 4-node floor,
which behaves more like online-serving's idle-while-ready pattern than batch inference's
efficient, scheduled utilization. Kept as a named, explicit alternative rather than silently
assuming the more favourable (lower-idle) figure applies."""

AI_GPU_UTILIZATION_FACTOR_RANGE: tuple[float, float] = (0.35, 0.52)
"""DERIVED, GROUNDED reasoning from Lei et al. 2026 (see citations.md) -- a bridging range, not a
single directly-reported figure, built from two of the paper's real statistics: online-serving
idle-energy share of 48-65% implies utilization (non-idle energy share) of roughly 35-52% as a
LOWER-BOUND proxy (idle power is not literally zero, so true utilization is somewhat higher than
this, not lower). Cross-checks reassuringly close to the paper's separately-reported cluster-wide
figure (41.6%, AI_GPU_CLUSTER_ENERGY_VS_CONTINUOUS_TDP_FRACTION below), despite being derived a
different way -- serving-heavy workloads (this project's case, per AMBIENT_AI_DEPLOYMENT_
ASSUMPTION = 'on_prem' LLM serving) plausibly sit at or below the cluster-wide average, since the
cluster mix also includes less-idle batch inference and training. Applied to negawatt's
AI-load-carbon figure as a sensitivity, not yet incorporated into that figure's GROUNDED status --
negawatt's own central_avg_kw implicitly assumes a utilization factor of 1.0 (continuous TDP
during active hours), which this range suggests is a conservative (high) assumption for carbon-
accounting purposes specifically."""

AI_GPU_CLUSTER_ENERGY_VS_CONTINUOUS_TDP_FRACTION: float = 0.416
"""GROUNDED -- same source (Lei et al. 2026), cluster-wide across all workload types (training,
batch inference, online serving) on the 756-GPU academic cluster over 31 days: total observed
energy was "only 41.6% of the energy the same GPUs would have consumed if they had run
continuously at TDP." This is the single most directly comparable figure to negawatt's own
central_avg_kw treatment (which implicitly assumes ~100% of continuous TDP during active hours,
scaled only by the diurnal shape) -- suggests negawatt's AI-load carbon figure could plausibly be
derated toward roughly 40-60% of its current value, pending a dedicated sensitivity run, not yet
performed in this project's own notebook. Cluster-wide (mixed workload), not serving-specific --
use the online-serving-specific range above where workload type is known."""

# ---------------------------------------------------------------------------
# UK marginal vs average grid carbon intensity (PROJECT.md Section 6 open question, refinement
# requested 2026-08-13)
# ---------------------------------------------------------------------------

UK_TIME_LOCATION_BASED_ACCOUNTING_DIVERGENCE_NOTE: str = (
    "GROUNDED (2026-08-13) -- Hoare Lea (UK building-services engineering consultancy), "
    "\"Understanding the UK grid carbon emissions data\" (25 Feb 2026, author Jacques Le Van, "
    "Senior Associate), directly fetched and read in full. Direct quote, using NESO's own "
    "time-and-location-resolved carbon data against 2025 figures: \"an office in London uses "
    "around 25% less carbon than it would be reported to have used when using the national "
    "average.\" Also: \"electrifying heating or EV charging without time-based control can "
    "increase demand during evening peaks, when grid carbon intensity is typically highest\" -- "
    "consistent with the general (multiply-corroborated across search results, though not "
    "independently primary-source-verified this session) pattern that GB carbon intensity is "
    "typically lowest overnight and during high-wind/high-solar midday periods, and highest "
    "during winter evening demand peaks.\n\n"
    "This is REAL, quantified evidence (from a professional engineering firm analysing actual "
    "NESO data, not a guess) that flat-annual-average carbon accounting can diverge from "
    "time/location-resolved accounting by an order of ~25% in a realistic case -- confirms this "
    "project's open caveat is a real, material-magnitude concern, not a minor footnote. It does "
    "NOT provide a solar-generation-hour-specific factor precise enough to numerically revise "
    "this project's calculations (the 25% figure is a REGIONAL example -- London vs national "
    "average -- not a time-of-day/solar-hours-specific figure).\n\n"
    "ROBUSTNESS CHECK performed with this magnitude: even applying an illustrative 25% haircut to "
    "solar's contribution alone (the largest single term in the annual-energy-basis avoided-carbon "
    "figure, 682,500 of 1,511,466 kWh/yr central case) -- hybrid net position moves from +85,928 "
    "to roughly +70,282 kgCO2e/yr, ceiling from +145,329 to roughly +122,977 kgCO2e/yr. BOTH REMAIN "
    "STRONGLY POSITIVE. The corrected headline finding is robust to this open caveat at the "
    "magnitude found here -- this is a genuine refinement opportunity for a future primary-source "
    "NESO time-of-day pull, not a threat to the current conclusion."
)
"""See citations.md. Supersedes the narrower framing of UK_MARGINAL_VS_AVERAGE_EMISSIONS_FACTOR_
NOTE below by adding a real, quantified (though regional rather than time-of-day-specific)
magnitude and an explicit robustness check against this project's own headline numbers."""

BREAK_EVEN_AVOIDED_CARBON_DROP_FRACTION_REQUIRED: dict[str, float] = {"hybrid": 0.6199, "ceiling": 0.7340}
"""DERIVED (2026-08-14, red-team response) -- PREFERRED primary robustness statement over the
illustrative 25% haircut above, since it requires no external citation at all, only arithmetic on
this project's own already-verified numbers: the fraction by which annual_carbon_avoided_kgco2e
would need to fall, relative to its central-case value, for net_annual_carbon_position_kgco2e_
central to reach exactly zero. hybrid: (138,601.43 - 52,673.00) / 138,601.43 = 0.6199 (avoided
carbon would need to drop 62.0% to zero out); ceiling: (198,002.04 - 52,673.00) / 198,002.04 =
0.7340 (73.4%). Both are large margins -- no single identified uncertainty in this analysis (the
~25% time/location-accounting magnitude, the solar-yield reconciliation, the utilization
derating) comes close to a 62-73% swing on its own. This is a stronger, citation-free robustness
argument than the illustrative haircut, and should be reported alongside it, not instead of it
(the haircut still illustrates a concrete, real-evidence-grounded scenario; this break-even
figure illustrates the total remaining margin)."""

UK_MARGINAL_VS_AVERAGE_EMISSIONS_FACTOR_NOTE: str = (
    "GROUNDED, but does NOT support a blanket 'marginal is 2-3x average' assumption -- Pimm, "
    "Barbour, Cockerill, Palczewski, \"Evaluating the regional potential for emissions reduction "
    "using energy storage,\" 2019 Offshore Energy and Storage Summit (OSES), IEEE, "
    "doi:10.1109/OSES.2019.8867357. Directly fetched and read (open-access accepted-manuscript "
    "PDF via White Rose Research Online). Uses GB regional half-hourly demand and Carbon "
    "Intensity API data, 11 May 2018 - 13 Jan 2019, to derive regional short-run marginal "
    "emissions factors (MEFs) via statistical regression, contrasted against regional average "
    "emissions factors (AEFs) for the same period. Direct quote: 'the regional average emissions "
    "factors are approximately similar in magnitude to the corresponding marginal factors' -- "
    "though regional MEFs themselves span a wide range, 28.8 gCO2/kWh (East Midlands) to 468.5 "
    "gCO2/kWh (South Scotland), reflecting large REGIONAL variation more than a "
    "marginal-vs-average gap at the national level.\n\n"
    "CAVEATS: (1) this is 2018-2019 data, well before the grid's further decarbonisation to "
    "today's ~131 gCO2/kWh annual-average factor -- the marginal generator mix has likely shifted "
    "since; (2) this paper does not address the SPECIFIC question this project needs answered -- "
    "whether solar's midday generation hours and Tier1/VSD's demand-shape-proportional savings "
    "hours see systematically different marginal intensity than the flat annual-average factor "
    "used in this project's calculations. That remains a genuinely open question, not resolved by "
    "this citation, and the direction is not obvious a priori: UK solar generates when renewable "
    "penetration is HIGHEST (midday), which could mean LOWER marginal intensity at those hours, "
    "the opposite of the 'peak periods have higher marginal intensity' intuition that motivated "
    "this line of enquiry. A live/historical NESO time-of-day intensity curve, not yet pulled in "
    "this project, would be needed to settle this for the current grid."
)
"""See citations.md for the full citation record. This note exists to record a real, checked
finding (marginal and average are of similar MAGNITUDE nationally, per this source) while being
explicit about what it does NOT settle (the solar-timing question), rather than letting the
research task quietly close without a clear next step."""
