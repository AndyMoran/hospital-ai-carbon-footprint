# hospital-ai-carbon-footprint

**Status: FROZEN, 2026-08-14.** Notebook 01 has been run fresh and every figure verified to match hand-computed predictions exactly, after two rounds of red-team review and correction. A new, separate project from `negawatt-bridge-med-ai` (see `PROJECT.md` Section 1 for why), reusing that project's frozen freed-kW and AI-load figures as external citations, not shared configuration.

**Headline, frozen result:** on the annual-energy basis (the correct basis for carbon accounting — see "Next step" below), both scenarios are net carbon-POSITIVE at the central case: hybrid +85,928.4 kgCO2e/yr, ceiling +145,329.0 kgCO2e/yr. This holds up under a break-even stress test (avoided carbon would need to fall 62%/73% to reach zero) and a real-evidence-grounded 25% haircut (+70,282 hybrid / +122,977 ceiling). The one standing, disclosed, unresolved weakness: the hybrid scenario's pessimistic stress-tail (all inputs simultaneously pessimistic, non-probabilistic) is genuinely negative, -14,523.3 kgCO2e/yr — see "What's genuinely still open" below.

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

## What's genuinely still open (known open at freeze, not blocking — full detail and reasoning in `citations.md`)

- The UK grid intensity figure (0.131 kgCO2e/kWh) was derived from a confirmed percentage change plus arithmetic cross-check, not read as a literal cell value from the primary spreadsheet — flagged for a follow-up spreadsheet check before use in a headline claim.
- The solar embodied-carbon figures are for representative/typical installations, not carport-mounted systems specifically (the parent project's `TIER2_SOLAR_CARPORT_KWP_RANGE` is a carport) — carports likely run higher due to racking share of embodied impact.
- The NHS Net Zero Supplier Roadmap's longer-term milestones and the original "Delivering a Net Zero NHS" (2020) report have been identified but not yet fetched and read directly.
- Embodied carbon of the Tier 1/Tier 2 efficiency measures themselves (LED, VSD, BMS), their operational carbon, networking/cooling infrastructure embodied carbon, and end-of-life disposal carbon — all out of scope for this pass, not researched at all, not quantified.
- No true P10/P90 exists for the annual-energy basis (only negawatt's peak-headroom basis was ever run through a Monte Carlo) — the illustrative stress bound is a non-probabilistic substitute.
- No time-aligned marginal-vs-average grid intensity analysis has been performed — the single most substantive open item. The break-even margin (62%/73%) and the illustrative 25% haircut both stand in for it, but the disclosed hybrid stress-tail (-14,523.3 kgCO2e/yr) is the one place this genuinely matters and remains unresolved.
- The ambient-documentation GPU embodied-carbon figure reuses the imaging hardware's per-GPU PCF figure, not an independently-sourced figure for that specific hardware.

## Governance

Vendor-neutral, same as `negawatt-bridge-med-ai`: manufacturer disclosures (NVIDIA's PCF, First Solar's stated figures) are cited as data sources, not endorsements. No specific hospital or NHS trust is named.

## History

`notebooks/01_carbon_footprint_calculation.ipynb` has been run and verified on the corrected annual-energy basis (2026-08-13), after a methodology error was caught: the original avoided-carbon calculation used negawatt-bridge-med-ai's `freed_kw` (a peak-headroom figure), understating annual avoided carbon by ~3.5x versus the correct annual-energy basis. The corrected, real-code-verified result is net carbon-POSITIVE in both scenarios (hybrid +85,928 kgCO2e/yr, ceiling +145,329 kgCO2e/yr central case), the opposite of the original run.

All three open items flagged after that correction have since been closed: the ambient-documentation embodied-carbon scope gap (now included, +656 kgCO2e central case); the ~20% solar-yield discrepancy between negawatt's figure and this project's own (reconciled against three converging MCS/PVGIS-based sources, landing at 750-1,050 kWh/kWp/yr); and the marginal-vs-average grid intensity question (not fully resolved with a primary time-of-day dataset, but real quantified evidence of its likely magnitude was found — Hoare Lea, ~25% divergence in a realistic case — and the headline finding is robust to a haircut of that size, +70,282 hybrid / +122,977 ceiling).

**Red-team review response (2026-08-14).** An external red-team review of this notebook's results and framing was independently checked, claim by claim (same discipline applied to every other source in this project). Four framing critiques were legitimate and are now addressed by reframing the notebook itself (Section 1a states peak-headroom vs annual-energy as two different metrics for two different questions, not competing estimates; Section 2 states explicitly that the utilization=1.0 headline is a deliberate conservative choice, not a best-guess; Section 4 reframes embodied-carbon payback as a non-causal sanity check, distinct from solar's genuinely self-referential payback in Section 6; Section 1b/7 state plainly that no true P10/P90 exists for the annual-energy basis). Two of the review's own numeric claims were checked and corrected: its "hybrid stress bound survives" claim used a mislabeled figure — correctly computed, the hybrid scenario's pessimistic stress-tail is genuinely NEGATIVE (-14,523.3 kgCO2e/yr, a real standing weakness, not resolved here); and its solar break-even-yield calculation (210 kWh/kWp) contained a formula error, corrected to 170.2 kWh/kWp (conclusion unaffected). One critique (a claimed GPU hardware mismatch) was refuted directly from negawatt-bridge-med-ai's own documented amortization convention. The review's proposed break-even-carbon-drop framing (61.99% hybrid / 73.40% ceiling — how far avoided carbon would need to fall to zero out the net position) was adopted as the new PRIMARY robustness statement, ahead of the illustrative 25% haircut. Full detail: `citations.md`, "Red-team response corrections." A revised second-round follow-up accepted these corrections and added three framing-only fixes (no new figures): the embodied-carbon "payback" language in Section 4 was tightened to remove the word "payback" entirely (asymmetric-comparison risk — GPU embodied carbon is counted, efficiency-equipment embodied carbon is not); an explicit statement was added that this is a carbon-accounting exercise, not an investment/ROI justification for the AI deployment (the AI load is a sunk cost); and an explicit included/excluded scope-boundary table was added covering networking, cooling, and end-of-life disposal carbon, none of which are costed here. One further follow-up suggestion — making the utilization-derated AI-load figure the headline instead of the 1.0-utilization figure — was considered and declined on citation-grade grounds (see `citations.md` for the reasoning). Full detail: `citations.md`, "Red-team follow-up (second round)."

## Freeze verification (2026-08-14)

The rebuilt notebook was run fresh end-to-end and every printed figure matched hand-computed predictions exactly, to the decimal, with no discrepancies, sign bugs, or re-derivations needed this time — a clean run. Key frozen figures: annual carbon avoided 138,601.4 kgCO2e/yr (hybrid) / 198,002.0 kgCO2e/yr (ceiling); AI load operational carbon 52,673.0 kgCO2e/yr (central, deliberately conservative); GPU embodied carbon 5,904.0 kgCO2e total (imaging 5,248.0 + ambient 656.0); net annual carbon position +85,928.4 kgCO2e/yr (hybrid) / +145,329.0 kgCO2e/yr (ceiling); break-even avoided-carbon-drop fraction 61.997% (hybrid) / 73.398% (ceiling); solar embodied-carbon payback 4.73 years central (3.64-6.26 range); break-even solar yield 170.2 kWh/kWp. The one disclosed, unresolved finding: hybrid's pessimistic stress-tail is -14,523.3 kgCO2e/yr, genuinely negative.

`config.py`, `notebooks/01_carbon_footprint_calculation.ipynb`, `citations.md`, and this file are frozen as of this date — no further figures will move without a new, explicitly reopened work item. `citations.md`'s "Open / not yet researched" section lists every known-open item and states explicitly why none is blocking.

**Post-freeze addition (2026-08-14, presentation only): visualization.** Added Section 8 to the notebook — two matplotlib charts (`figures/headline_decomposition.png`, avoided carbon vs AI load carbon vs net position; `figures/robustness_checks.png`, net position under the central case, the 25% haircut, and the pessimistic stress bound) built by re-plotting numbers already computed and verified in Sections 1b/2/5/7. This introduces no new figures and does not reopen the freeze — added `matplotlib>=3.9` to `pyproject.toml`'s dependencies (run `uv sync` before the next notebook execution to pick it up).

**Post-freeze addition (2026-08-14, presentation only): no-mitigation reference.** Every result above answers "AI load + efficiency measures together" — none showed the counterfactual of installing the AI system with no measures at all. Added to Section 5: if nothing is done (`config.EXTERNAL_NEGAWATT_SCENARIO_MEASURES_FRACTION["baseline"] = 0.0`, already-GROUNDED, already in negawatt-bridge-med-ai's own config), the net position is simply the negative of the AI load's own operational carbon: **-52,673.0 kgCO2e/yr** central case (-18,435.6 to -27,390.0 under the utilization-derated range), plus the same one-time 5,904.0 kgCO2e embodied cost either way. This is a single re-expressed already-verified number, not a new modeled scenario — deliberately kept out of `CARBON_RESULTS_SCHEMA`/the persisted parquet (both Section 4's and Section 5's other formulas divide by avoided carbon, undefined at exactly zero), used only as a reference line in Section 5's output and a fourth, scenario-independent bar in `figures/robustness_checks.png`. Hybrid's central case is 138,601.4 kgCO2e/yr better than doing nothing; ceiling's is 198,002.0 kgCO2e/yr better. Frozen scenario rows unchanged. See `citations.md`, "No-mitigation reference."

**Post-freeze addition (2026-08-14, presentation only): chart orientation + glossary.** On feedback that the charts should read the other way round — no mitigation showing as a straightforward positive (carbon added), mitigation showing as negative (a net reduction) — the two chart PNGs now plot `carbon_impact = -1 x net_position`: positive = net carbon added, negative = net carbon avoided, the everyday "carbon negative = good" convention. This is the same numbers as everywhere else in this project, sign-flipped only inside the chart-plotting code — every printed number in the notebook and every constant in `config.py` (e.g. `HYBRID_SCENARIO_STRESS_LOW_NET_POSITION_KGCO2E = -14,523.3`) keeps its original "net position" sign, so nothing frozen changed. A short glossary (hybrid, ceiling, central case, 25% haircut, stress bound, no mitigation) is now printed directly above the charts rather than left implicit. See `citations.md`, "Chart orientation and glossary."
