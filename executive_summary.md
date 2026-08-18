# Hospital AI Carbon Footprint: Does Efficiency-Driven Carbon Avoidance Offset an AI Diagnostic System's Own Footprint?

**Executive Summary**
Status: Frozen, 2026-08-14 — calculation complete, run fresh end-to-end, every figure independently re-verified against hand-computed predictions.
Scope: Mid-size UK acute hospital archetype (vendor-neutral; no specific hospital or vendor named). Extends `negawatt-bridge-med-ai`, reusing that project's frozen figures as external citations, not shared configuration.

---

## Purpose

A prior project (`negawatt-bridge-med-ai`) established that a hospital's own energy-efficiency measures can free material *grid capacity* to host an on-site AI-diagnostic compute cluster without network reinforcement — a capacity-planning question. It left open a separate, harder question: even if the capacity fits, does the *carbon* balance out? An AI compute cluster carries its own operational energy draw and one-time embodied manufacturing footprint. This project asks directly: **once the AI system's own carbon is counted honestly, do the hospital's efficiency measures still leave the site carbon-better-off, or worse?**

The project was scoped to report either answer honestly, including a negative one — and in fact produced a false negative on its first run, corrected before publication (see Verification, below).

## Methodology

The model combines four already-cited or newly-researched inputs on a single, consistent basis:

1. **AI compute load operational carbon** — energy draw (45.9 kW central case, combining imaging-diagnostic and ambient-clinical-documentation workloads, reused from the capacity project) converted to annual carbon using the current UK grid intensity factor (0.131 kgCO2e/kWh, 2026 DESNZ statutory conversion factor).
2. **AI hardware embodied carbon** — one-time cradle-to-gate manufacturing footprint, from NVIDIA's own ISO 14067-conformant Product Carbon Footprint disclosure, covering both the imaging compute nodes and the ambient-documentation GPU hardware.
3. **Avoided carbon from hospital efficiency measures** — Tier 1 (lighting/building-management-system) and Tier 2 (variable-speed-drive plant, solar carport) measures, valued on their **annual energy** impact (the correct basis for a carbon question), not the peak-hour capacity impact used in the parent project (the correct basis for a grid-connection question). This distinction is the single most consequential methodological decision in the project — see Verification.
4. **Solar PV's own embodied carbon**, valued separately against a reconciled UK generation-yield range, as a genuinely self-referential payback calculation distinct from the AI-hardware comparison above.

Every assumption is recorded in a single configuration source, tagged by evidentiary status (GROUNDED / PROVISIONAL / DELIBERATE / FORWARD-LOOKING / OMITTED), with a citation required before any figure is treated as GROUNDED. Every number in this summary is reproducible from that configuration file and its producing notebook.

## Headline Findings

| Metric | Hybrid (realistic, ~70% of measures) | Ceiling (best case, 100% of measures) |
|---|---|---|
| Annual carbon avoided by efficiency measures | 138,601 kgCO2e/yr | 198,002 kgCO2e/yr |
| AI compute load's own annual operational carbon (central case) | 52,673 kgCO2e/yr | 52,673 kgCO2e/yr |
| **Net annual carbon position** | **+85,928 kgCO2e/yr** | **+145,329 kgCO2e/yr** |
| Break-even margin (how far avoided carbon would need to fall to reach zero) | 62.0% | 73.4% |
| Position under an illustrative 25% carbon-accounting haircut | +70,282 kgCO2e/yr | +122,977 kgCO2e/yr |
| Position under a simultaneous worst-case ("stress bound") input set | **-14,523 kgCO2e/yr (negative)** | +1,827 kgCO2e/yr |
| Position with the AI system installed and zero efficiency measures (not scenario-dependent) | -52,673 kgCO2e/yr | -52,673 kgCO2e/yr |
| One-time AI hardware embodied carbon (not scenario-dependent) | 5,904 kgCO2e | 5,904 kgCO2e |
| Solar PV embodied-carbon payback period (not scenario-dependent) | 4.73 years (central), 3.64–6.26 years (range) | 4.73 years (central), 3.64–6.26 years (range) |

**The central-case finding is unambiguous and well-supported: both scenarios are net carbon-positive**, and the break-even margin — the primary robustness statement — shows avoided carbon would need to collapse by roughly two-thirds to three-quarters before that reverses. No single identified uncertainty in the analysis approaches a drop of that size.

**One standing, disclosed weakness is not resolved by this finding.** Under a non-probabilistic stress test where every material input is simultaneously pushed to its least favourable plausible value, the hybrid scenario's position turns negative. This is reported as a real, open vulnerability specific to the hybrid (partial-rollout) scenario, not smoothed into the central-case result.

## Verification and Quality Assurance

Following the initial calculation, the model was subjected to the same adversarial-review discipline used in the parent capacity project, across two structured rounds:

- **A methodology error identified and corrected before any external review.** The first calculation valued avoided carbon using the capacity project's peak-hour headroom metric — the correct basis for a grid-connection question, not a carbon-accounting one — understating true annual avoided carbon by roughly 3.5x and producing a false net carbon-*negative* headline. Rebuilding the calculation on the correct annual-energy basis, and independently re-verifying it against the parent project's actual written intervention data, reversed the finding to net-positive.
- **An eight-point external red-team critique, addressed in full.** Legitimate framing concerns were incorporated directly: the AI load's conservative operational-carbon estimate is now explicitly labelled as a deliberate upper bound rather than a best guess; the embodied-carbon "days to absorb" figure was relabelled to remove any implication of a lifecycle payback claim (it is an asymmetric comparison — AI hardware embodied carbon is counted, the efficiency equipment's own embodied carbon is not); and an explicit statement was added that this is a carbon-accounting exercise, not an investment case for the AI deployment.
- **Two arithmetic errors identified within the critique itself, not just the model.** This project's verification standard was applied to the reviewer's own claims. A "the pessimistic stress bound survives in both scenarios" claim used a mislabeled figure — applying the ceiling scenario's value to the hybrid scenario without its correct partial-rollout discount; correctly computed, the hybrid stress-bound result is genuinely negative, as reported above. A proposed break-even solar-yield calculation contained a formula error (a spurious extra term), corrected without changing the underlying conclusion.
- **One claim refuted using the source project's own documentation.** A claimed AI-hardware power/embodied-carbon mismatch was resolved by quoting the parent project's own documented amortization convention (node power including host overhead, divided by GPU count) — the same method already used consistently for both the power and embodied-carbon per-GPU figures.
- **The reviewer's strongest suggestion was adopted.** The break-even-carbon-drop-margin statement, proposed during review, replaced an illustrative percentage haircut as the primary robustness argument, because it is pure arithmetic on already-verified figures with no independent citation risk.

## Limitations

This is a partial-boundary carbon-accounting model, not a full lifecycle assessment. Specifically excluded from scope:

- Embodied carbon of the efficiency equipment itself (lighting controls, variable-speed drives, solar racking beyond the panel), and that equipment's own operational carbon.
- Embodied carbon of networking infrastructure supporting the AI workload, and of any dedicated cooling infrastructure.
- End-of-life disposal carbon for either the AI hardware or the efficiency equipment.
- A real time-aligned marginal-versus-average grid-intensity analysis. No settlement-level (sub-annual, sub-national) carbon-intensity data was obtained; the break-even margin and an illustrative 25% haircut, both grounded in real published evidence of the likely magnitude, stand in for this missing analysis. This is the single most consequential open item, and the one place the disclosed hybrid stress-tail weakness genuinely could matter.
- No probabilistic (P10/P90) uncertainty range exists for the annual-energy basis used throughout this project — only the parent project's peak-headroom basis was run through a Monte Carlo simulation. The stress-bound figures reported above are a non-probabilistic limit test, not a confidence interval.
- The ambient-clinical-documentation hardware's embodied-carbon figure reuses the imaging hardware's per-GPU disclosure rather than an independently sourced figure for that specific configuration.

## Governance

Vendor-neutral, consistent with the parent project: manufacturer disclosures (NVIDIA's Product Carbon Footprint data, published solar-industry embodied-carbon figures) are cited as data sources, not endorsements. No specific hospital, NHS trust, or vendor is named in the model or this summary.

## Conclusion

Under the evidentiary standard and analysis boundary documented above, a hospital's energy-efficiency measures produce a net carbon-positive outcome once an on-site AI-diagnostic compute system's own operational and embodied carbon are counted against them — both at a realistic partial rollout and at full best-case deployment, and the finding holds under a substantial break-even stress margin. This is not, however, an unconditional result: under a simultaneous worst-case input set, the partial-rollout scenario's position turns negative, a disclosed and currently unresolved vulnerability. The most consequential remaining evidence gap — real time-aligned marginal-versus-average grid carbon intensity — has not been closed with primary settlement-level data; doing so is the clearest next step for anyone seeking to tighten this finding further.
