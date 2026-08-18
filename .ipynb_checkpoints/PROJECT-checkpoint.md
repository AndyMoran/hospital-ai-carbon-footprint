# hospital-ai-carbon-footprint — Project Constitution

## 1. Relationship to negawatt-bridge-med-ai

This is a new, separate project — not an extension of `negawatt-bridge-med-ai`. That decision was made explicitly (recorded in that project's `citations.md`: *"If pursued later, treat as a new, separate research task, not an extension of the figures above"*) and re-confirmed when this project was scoped: the evidence base is materially different (life-cycle-assessment and embodied-carbon data, UK grid carbon-intensity statistics, and NHS procurement policy text, versus that project's electrical-capacity-engineering citations), and mixing the two would blur two different verification standards under one Traceability Mandate right after `negawatt-bridge-med-ai` was explicitly frozen.

This project reuses specific **already-verified outputs** from `negawatt-bridge-med-ai` as external, cited inputs — not as shared live configuration. Those figures are frozen as of the parent project's 2026-08-12 status and are re-cited here, not recomputed. See `config.py`'s "External inputs" section.

## 2. Purpose

`negawatt-bridge-med-ai` answered a capacity question: can hospital efficiency measures free enough grid headroom to host an on-site AI-diagnostic compute load. This project asks the natural follow-on question that project deliberately declined to answer without dedicated research: **what is the carbon accounting picture** — operational and embodied — of doing so, and does it hold up against actual NHS net-zero procurement policy, not a paraphrase of it?

Three sub-questions, each requiring its own evidence base:

1. **Operational carbon**: what is the UK grid carbon-intensity figure that should be used to value the freed capacity (and the AI load's own operational draw) in CO2e terms?
2. **Embodied carbon**: what is the real, disclosed (not estimated) embodied-carbon cost of the AI compute hardware and the solar capacity used as one of the efficiency measures — and does it change the "efficiency frees capacity" story once accounted for?
3. **Policy fit**: what does NHS net-zero procurement policy actually require, in its own text, and does a negawatt-style capacity/efficiency programme engage with those requirements, help meet them, or sit outside their scope entirely?

## 3. Governing principles (carried over from negawatt-bridge-med-ai)

- **Configuration, not magic numbers.** Every material assumption lives in `src/carbon_footprint/config.py`, named and tagged with a status: **GROUNDED** (named, dated source), **PROVISIONAL** (a working figure, not yet cited), **DELIBERATE** (a scoping choice), **FORWARD-LOOKING** (depends on someone else's future decision), or **OMITTED** (acknowledged, not modelled).
- **Traceability Mandate.** Every number in this project's eventual outputs must be traceable to `config.py` and a recorded citation in under 60 seconds.
- **A citation is not real until it's in `citations.md`**, with source, date accessed, and — critically, learned the hard way on the parent project — independently verified against the primary source text, not accepted because it sounds plausible or was handed over by a third party.
- **A null result is a deliverable.** If a figure cannot be found or a policy claim cannot be verified, that is recorded explicitly, not silently patched with a plausible-sounding number.
- **Vendor-neutral.** No specific hospital, GPU vendor, or solar manufacturer is named as a subject of analysis — manufacturer disclosures (e.g. NVIDIA's PCF) are cited as data sources, not endorsements.

## 4. Environment & Engineering Conventions

Matched to `negawatt-bridge-med-ai`'s stack, for consistency across both projects — this is a
direct decision, not because this project's own computational needs demand the full stack. The
calculations here are lighter (combining a handful of already-verified external figures via
multiplication/scaling, not an hourly time-series simulation), so expect a single notebook rather
than six staged ones — but the tooling and conventions below apply regardless.

- **Environment management: `uv`, strictly enforced.** A `setup.sh` bootstrap script creates a
  project-specific `.venv`, verifies the active Python executable path, registers a dedicated
  Jupyter kernel (`hospital-ai-carbon-footprint (uv)`), and smoke-tests the core libraries before
  any notebook is trusted to run.
- **Cross-project kernel usage is prohibited.** Always select this project's own kernel, never
  `negawatt-bridge-med-ai (uv)` or any shared/global kernel — the two projects' dependency sets
  and config modules must not leak into each other at runtime, matching the "external citation,
  not shared config" boundary set in Section 1.
- **Polars, not pandas**, as the primary dataframe library, for consistency with the parent
  project's convention — NumPy/SciPy/Matplotlib available as needed.
- **Schema-first design.** Any dataset this project produces gets a schema defined in
  `src/carbon_footprint/schemas.py` (mirroring `negawatt`'s `schemas.py`), validated before being
  trusted downstream — not inferred informally from whatever a notebook happens to produce.
- **`tests/test_schemas.py`** — config and schema self-checks, run before any headline number is
  treated as reproducible.
- **Data handoffs via `data/{raw,intermediate,processed}/`**, Parquet format, matching the parent
  project's stage-to-stage convention — even though this project is likely to have fewer stages.
- **`pyproject.toml`** for `uv`-managed dependencies; **`figures/`** for any output charts, held
  to the same Tufte-compliant standard as the parent project's own figure conventions.

None of this exists yet — no `.venv`, no `pyproject.toml`, no `setup.sh`, no notebooks. This
section fixes the convention now, before any code is written, exactly so nobody (including a
future session) has to guess later — the same reasoning `negawatt-bridge-med-ai`'s own
constitution used.

## 5. Scope

**In scope:**
- UK grid carbon-intensity figures suitable for valuing operational electricity in CO2e terms (both a current annual-average statutory figure and live/real-time context).
- Embodied-carbon figures for AI-compute hardware (GPU baseboard/server level) from manufacturer Product Carbon Footprint disclosures or equivalent ISO-conformant LCA sources.
- Embodied-carbon figures for solar PV, adjusted for UK generation conditions, at a granularity usable against the parent project's solar-carport assumption.
- The actual current text of NHS net-zero procurement policy (Carbon Reduction Plan / Net Zero Commitment requirements, thresholds, and the government PPN 006 policy it implements).

**Out of scope (for now — may be revisited with its own dedicated research pass, per the same standard):**
- Full Scope 3 supply-chain carbon accounting for a real hospital or NHS trust.
- Embodied carbon of the hospital building fabric or the Tier 1/Tier 2 efficiency measures themselves (LED fittings, VSD units, BMS controls) — a real gap, flagged not modelled.
- A formal life-cycle assessment (LCA) to ISO 14040/14044 standard — this project cites others' LCAs, it does not perform one.
- Financial/cost modelling of carbon abatement (£/tCO2e) — `negawatt-bridge-med-ai` already found its own cost model structurally not computable (unsourced capex); this project does not attempt to fill that gap with carbon-specific costs either, without dedicated research.

## 6. Open questions this scaffold does not yet resolve

- Is the UK grid intensity figure used here (DESNZ 2026, 0.131 kgCO2e/kWh) the right one for this analysis, or should a marginal/forecast figure be used instead, given the freed capacity's use is prospective, not historical? (Flagged in `config.py`.)
- The solar embodied-carbon figures found are for representative/typical installations, not carport-mounted systems specifically — carports are elevated ground-mount structures where racking share of embodied carbon runs higher than rooftop. Needs a scope-matched follow-up.
- Whether a negawatt-style capacity/efficiency programme is itself a procurable "supplier" service under NHS net-zero procurement policy, or whether that policy applies to hardware/service vendors only — not yet researched.

## 7. Next steps (not yet started)

A calculation notebook (or equivalent) that combines: `negawatt-bridge-med-ai`'s freed-kW and AI-load figures, this project's grid-intensity and embodied-carbon figures, to produce an operational-carbon-avoided-per-year figure and an embodied-carbon payback estimate for the GPU hardware and solar measures. Not built yet — this scaffold is research-and-structure only, per the same "research first, build second" discipline used throughout `negawatt-bridge-med-ai`.
