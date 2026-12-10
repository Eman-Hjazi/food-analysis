---
name: client-report-writer
description: Write or revise the client-facing report and presentation of an analysis project for a non-technical manager. Use when the user asks for the report, the executive summary, recommendations, the limits section, README results, or slide content built from notebook results. Not for writing analysis code.
---

# Client report writer

Audience: an operations manager, not a data scientist. Language: Arabic unless told otherwise. Plain words, short sentences, numbers with units.

## Inputs
Read `reports/results.json` and the figures in `reports/figures/`. If a number you want is not there, **go back to the notebook**; do not estimate it.

## Structure (in this order)
1. **Summary in 5 lines.** Line 1 starts with the single most important finding and its number. No jargon.
2. **Short answer per client question**, 3-5 sentences each, with its chart. Chart titles state the result.
3. **At least 3 recommendations**, each as: *Decision* → *Number that supports it* → *KPI that will measure success* (with direction and target if one can be justified).
4. **Limits**: what the data cannot prove (association is not causation, no costs/margins/stock-outs, anonymised cities, missing weeks, date caveat, forecasting window).
5. Appendix: data quality table (problem, count, decision, reason).

## Style rules
- Every number appears in the notebook. Round sensibly and keep the same rounding everywhere.
- Label each conclusion as **proven by the data** or **possible explanation only**.
- Do not use the word "causes" (يسبب) without an experiment; use "is associated with" / "تقترن بـ".
- Explain a statistical term once in plain words (e.g. CV = how much demand swings relative to its average).
- Say how AI was used (what it produced, what a human checked) in the last slide or README section.
- Keep the slide deck to: problem, data and quality, top two findings, recommendations, limits and AI use.
