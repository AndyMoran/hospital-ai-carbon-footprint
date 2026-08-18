# hospital-ai-carbon-footprint

**Status: Scaffold complete — one research pass done, no calculations built yet.** A new, separate project from `negawatt-bridge-med-ai` (see `PROJECT.md` Section 1 for why), reusing that project's frozen freed-kW and AI-load figures as external citations, not shared configuration.

## What this is

The carbon-accounting extension `negawatt-bridge-med-ai` explicitly declined to build without dedicated research (see that project's `citations.md`, "Carbon-neutrality / procurement-standard analysis"). This project is that dedicated research pass: real UK grid carbon-intensity figures, real manufacturer embodied-carbon disclosures for AI hardware and solar PV, and the actual current text of NHS net-zero procurement policy — not recalled numbers.

## Repository layout

```
hospital-ai-carbon-footprint/
├── PROJECT.md                          scope, boundaries, governing principles
├── README.md                           this file
├── citations.md                        dated, verified source citations
└── src/carbon_footprint/
    └── config.py                       every assumption, named and status-tagged
```

## What's been found (2026-08-12 research pass)

| Question | Answer | Status |
|---|---|---|
| UK grid carbon intensity (annual-average, for operational-carbon accounting) | 0.131 kgCO2e/kWh (2026 DESNZ factor, down from 0.177 in 2025) | GROUNDED, one caveat — see `config.py` |
| AI-compute GPU embodied carbon | 1,312 kg CO2e cradle-to-gate per HGX H100 baseboard (8 GPUs); 164 kg CO2e/GPU | GROUNDED — NVIDIA's own ISO 14067-conformant PCF disclosure |
| Solar PV embodied carbon | 500–615 kg CO2e/kWp (monocrystalline); 20–34 gCO2e/kWh UK-adjusted | GROUNDED — supersedes the outdated 2,560 kg CO2e/kWp figure still in circulation |
| NHS net-zero procurement policy | Full CRP required ≥£5m/year contracts; NZC below that; net zero by 2050 minimum; 5 named Scope 3 categories required | GROUNDED — read from the actual current primary policy text, not a summary |

Full sourcing, direct quotes, and caveats for every figure: `citations.md`. Every figure's evidentiary status and reasoning: `src/carbon_footprint/config.py`.

## What's genuinely still open

- The UK grid intensity figure (0.131 kgCO2e/kWh) was derived from a confirmed percentage change plus arithmetic cross-check, not read as a literal cell value from the primary spreadsheet — flagged for a follow-up spreadsheet check before use in a headline claim.
- The solar embodied-carbon figures are for representative/typical installations, not carport-mounted systems specifically (the parent project's `TIER2_SOLAR_CARPORT_KWP_RANGE` is a carport) — carports likely run higher due to racking share of embodied impact.
- The NHS Net Zero Supplier Roadmap's longer-term milestones and the original "Delivering a Net Zero NHS" (2020) report have been identified but not yet fetched and read directly.
- Embodied carbon of the Tier 1/Tier 2 efficiency measures themselves (LED, VSD, BMS) — out of scope for this pass, not researched at all.

## Governance

Vendor-neutral, same as `negawatt-bridge-med-ai`: manufacturer disclosures (NVIDIA's PCF, First Solar's stated figures) are cited as data sources, not endorsements. No specific hospital or NHS trust is named.

## Next step

`notebooks/01_carbon_footprint_calculation.ipynb` has been run once (2026-08-12) and then substantially corrected (2026-08-13) after a methodology error was caught: the original avoided-carbon calculation used negawatt-bridge-med-ai's `freed_kw` (a peak-headroom figure), understating annual avoided carbon by roughly 5x versus the correct annual-ENERGY basis, real-code-verified against negawatt's own written intervention-library data. The corrected notebook is net carbon-POSITIVE in both scenarios, the opposite of the original run. A GPU-utilization-derating sensitivity (grounded in real execution-idle research) and a marginal-vs-average grid intensity check (grounded, but inconclusive on the specific solar-timing question) were also added — see `citations.md`. Awaiting a fresh execution of the corrected notebook.
