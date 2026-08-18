If a hospital installs an on-site AI-diagnostic compute cluster, does its own energy-efficiency programme actually offset the carbon that cluster adds — or is that just a comforting assumption?

I built a carbon-accounting model to find out, reusing the verified figures from an earlier grid-capacity project of mine, but recomputed on the correct basis for a carbon question (annual energy, not peak-hour headroom — the first version of this used the wrong one and got a false negative result. More on that below).

The headline, frozen and independently re-verified: at the realistic (hybrid) efficiency-measures scenario, the site is net carbon-positive by +85,928 kgCO2e/yr; at the best-case (ceiling) scenario, +145,329 kgCO2e/yr. Avoided carbon would need to collapse by 62% (hybrid) or 73% (ceiling) before that flips to zero — a large margin. Installing the AI system with zero efficiency measures, by contrast, costs the site -52,673 kgCO2e/yr, straightforwardly negative.

What I want to flag isn't the number — it's what happened on the way to it:

→ A real methodology error, caught before publishing. The first version valued avoided carbon using a peak-hour capacity metric instead of an annual-energy one — right for a grid-connection question, wrong for a carbon one — and understated the true figure by roughly 3.5x, producing a false net-negative headline. Corrected and re-verified against the source project's real written data.

→ A red-team review of my own results, itself checked line by line — and found to contain two real arithmetic errors of its own (a mislabeled stress-test figure, a formula bug in a break-even calculation). Both caught, both corrected, credited in the write-up. Verification discipline doesn't stop at my own numbers.

→ One standing, disclosed weakness, not smoothed over: under simultaneous worst-case assumptions, the hybrid scenario's carbon position turns negative (-14,523 kgCO2e/yr). It's in the headline chart, not a footnote.

→ An explicit scope boundary: this doesn't count the embodied carbon of the efficiency equipment itself, or of the AI hardware's networking, cooling, or end-of-life disposal. Stated plainly, not implied away.

Every figure traces back to a config file and a notebook cell. No hospital or vendor is named.

Full methodology and findings in the article below.

#EnergyTransition #NHS #CarbonAccounting #HealthTech #DataAnalytics #NetZero
