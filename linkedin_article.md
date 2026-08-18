# Does hospital efficiency actually offset AI's carbon, or just its grid footprint?

## The question

An earlier project of mine (Negawatt Bridge) asked whether a hospital's own energy-efficiency measures could free up enough spare *grid capacity* to host an on-site AI-diagnostic compute cluster without waiting years for network reinforcement. That's a capacity-planning question, and the answer, carefully caveated, was yes.

It left a different question sitting unanswered: even if the capacity fits, does the *carbon* balance out? An AI compute cluster has its own operational energy draw and its own embodied manufacturing footprint. Efficiency measures avoid real carbon. Do the two actually net out in the hospital's favour, or is that just an assumption people reach for because it sounds right?

This project answers that question directly, reusing the frozen, already-verified figures from the capacity project as external citations — not shared configuration — and building a dedicated carbon-accounting calculation on top.

## The approach

The model combines:

1. **The AI compute load's own operational carbon** — energy draw (45.9 kW central case, combining imaging and ambient-documentation workloads) converted to annual carbon using the current UK grid intensity factor (0.131 kgCO2e/kWh, the 2026 DESNZ figure).
2. **The AI hardware's one-time embodied carbon** — manufacturer-disclosed cradle-to-gate figures (NVIDIA's own ISO 14067-conformant PCF data) for both the imaging and ambient-documentation GPU hardware, 5,904 kgCO2e combined.
3. **Avoided carbon from the hospital's efficiency measures** — the same Tier 1 (lighting/BMS) and Tier 2 (variable-speed-drive plant, solar) measures from the capacity project, but valued on their *annual energy* impact, not their peak-hour capacity impact — a distinction that turned out to matter enormously (see below).
4. **Solar PV's own embodied carbon**, valued against a reconciled UK generation-yield range, as a separate, genuinely self-referential payback calculation.

Every assumption lives in one configuration file, tagged GROUNDED, PROVISIONAL, DELIBERATE, FORWARD-LOOKING, or OMITTED — the same discipline as the capacity project. No number is treated as sourced without a citation recorded against it.

## The mistake I want to talk about first

The first version of this model produced a net carbon-*negative* headline — the AI load appeared to cost more carbon than the efficiency measures avoided. That result was wrong, and the reason why is worth explaining, because it's an easy trap.

The capacity project's `freed_kw` figure measures instantaneous demand reduction at the site's *worst hour of the year* — the right metric for "can new load connect without grid reinforcement," a capacity-planning question. It is not the right metric for "how much CO2 was avoided this year" — a carbon-accounting question, which needs the *cumulative annual energy* impact of the same measures. Using the peak-hour figure for a carbon claim understated the true annual avoided carbon by roughly 3.5x, and manufactured a false negative.

Rebuilding the calculation on the correct annual-energy basis — real-code-verified against the capacity project's actual written intervention data, not a hand-reconstruction — reversed the finding entirely.

## The headline finding

On the corrected, verified annual-energy basis:

| Scenario | Annual carbon avoided | AI load's own carbon | Net position |
|---|---|---|---|
| Hybrid (realistic, ~70% of measures) | 138,601 kgCO2e/yr | 52,673 kgCO2e/yr | **+85,928 kgCO2e/yr** |
| Ceiling (best case, 100% of measures) | 198,002 kgCO2e/yr | 52,673 kgCO2e/yr | **+145,329 kgCO2e/yr** |

Both scenarios are comfortably net carbon-positive at the central case. The AI load's own operational-carbon figure is deliberately the conservative (upper-bound) estimate — real-world GPU utilization research suggests it likely overstates actual draw by roughly half, which would make both results stronger, not weaker.

**The primary robustness check** is a break-even statement, not a probability distribution: avoided carbon would need to fall by 62% (hybrid) or 73% (ceiling) before the net position reaches zero. No single uncertainty identified in this analysis — utilization derating, a real-evidence-grounded 25% haircut for how carbon accounting can diverge between flat-annual-average and time/location-specific methods, or the solar-yield range — comes close to a drop of that size on its own.

**The counterfactual, made explicit.** None of the figures above show what happens if the hospital installs the AI system and does nothing else. That's simply the AI load's own footprint with nothing to offset it: -52,673 kgCO2e/yr. Both scenarios sit well above that floor — hybrid by 138,601 kgCO2e/yr, ceiling by 198,002 kgCO2e/yr.

## The part I actually want to talk about

As with the capacity project, the more interesting story is what happened when the results were reviewed adversarially — including a structured, eight-point external red-team critique, addressed in two rounds.

**Two real errors, caught in the critique itself, not just the model.** This project's working discipline is to verify every claim regardless of source — including a red team's own arithmetic. That discipline paid off twice. First, the critique's claim that a "pessimistic stress bound" held up in both scenarios used a mislabeled figure: applying the ceiling-scenario's stress value to the hybrid scenario without its correct 70% phasing discount. Correctly computed, the hybrid scenario's pessimistic stress-tail is genuinely negative (-14,523 kgCO2e/yr) — a real, disclosed, unresolved weakness, not the reassuring result the critique reported. Second, a proposed "break-even solar yield" calculation contained a spurious extra term, giving 210 kWh/kWp instead of the correct 170.2 kWh/kWp (the underlying conclusion — that the real UK yield range is far above this figure — was unaffected).

**One claim refuted using the source project's own documentation.** The critique flagged an apparent GPU hardware mismatch (a per-GPU power figure that didn't match published chip specifications). It wasn't a mismatch — it was the capacity project's own node-power-including-host-overhead convention, divided across 8 GPUs per node, the identical amortization method already used for the embodied-carbon-per-GPU figure. Quoting the source project's own docstring settled it.

**Genuinely useful critiques, adopted.** Several framing points were legitimate and changed the final write-up: the embodied-carbon "days to absorb" figure for the AI hardware was reframed explicitly as a non-causal sanity check rather than anything resembling a lifecycle "payback" (it compares AI hardware embodied carbon, which is counted, against efficiency-measure savings, whose own embodied carbon is not counted — an asymmetric comparison if mislabeled). An explicit statement was added that this is a carbon-accounting exercise, not an investment case for the AI deployment — the AI load is treated as a sunk operational cost throughout. And the break-even-margin statement itself, proposed by the reviewer, was adopted as the primary robustness argument ahead of the illustrative haircut, because it's pure arithmetic on already-verified numbers with no citation risk of its own.

## What this is, and isn't

This is a partial-boundary carbon-accounting model, not a full lifecycle assessment. It explicitly does not include: the embodied carbon of the efficiency equipment itself (VSDs, lighting controls, solar racking beyond the panel), that equipment's own operational carbon, networking or cooling infrastructure embodied carbon, or end-of-life disposal carbon for either the AI hardware or the efficiency equipment. None of these have been quantified, and none is claimed to be immaterial — they're stated boundaries, not swept-under-the-rug gaps.

It also does not include a real time-aligned marginal-versus-average grid-intensity analysis (no settlement-level carbon data was pulled) — the break-even margin and an illustrative 25% haircut both stand in for that missing analysis, and the disclosed hybrid stress-tail weakness is the one place where it would genuinely matter.

What it is: a real, reproducible, honestly-caveated answer, built and then deliberately attacked — by an external reviewer and by the same standard applied to my own earlier mistake — before being called finished.

If you work in NHS sustainability, hospital estates, or healthcare AI deployment and this carbon question is a live one for you, I'd like to hear from you.
