---
name: promo-effect-test
description: Measure how much e-mail promotions, home-page features or discounts change demand in weekly panel data (week x center x meal). Use when the user asks whether an offer works, how much it lifts orders, how to test the difference statistically, or how discount relates to orders. Not for plain descriptive charts or forecasting.
---

# Promo effect test

Offers are not randomly assigned: popular meals are promoted more, and offers usually come with a discount. A raw comparison of "rows with offer vs rows without" therefore overstates the effect. Follow these steps.

## Steps
1. **Define groups** from `emailer_for_promotion` and `homepage_featured`: `none`, `email`, `home`, `both`, and `any_promo`.
2. **Paired comparison (main answer).** For each (`center_id`, `meal_id`) pair that has weeks both with and without the offer, take the mean of `log(num_orders)` in each condition. Lift = `exp(mean(diff)) - 1`. Report the number of pairs and the share of pairs with a positive difference.
3. **Uncertainty.** Bootstrap the pair differences (2,000 resamples, `RANDOM_STATE = 42`) for a 95% interval, and run a Wilcoxon signed-rank test on the differences. With hundreds of thousands of rows p-values are tiny, so **lead with the effect size and interval, not the p-value.**
4. **Sensitivity.** Repeat after winsorising `num_orders` at the 1st/99th percentile.
5. **Fixed-effects regression.** Demean `log(num_orders)` and the regressors by pair and by week (alternate the two demeanings ~12 times), then OLS with standard errors clustered by pair. Fit twice: without and with `discount_pos = max(0, (base_price - checkout_price) / base_price)`. The change between the two fits shows how much of the lift travels with the discount.
6. **Discount elasticity.** Use only rows with no offer, within-pair, regress `log(num_orders)` on `discount_pos`; report the effect of +10 percentage points.
7. **Print row counts** after every filter and say how many pairs enter each comparison.

## Reporting rules
- Give each effect as a percentage with its interval and the method it came from; show the range across methods rather than a single number.
- Separate **what the data prove** (association, size, consistency across pairs) from **possible explanations** (targeting, cannibalisation, timing).
- Never write that the offer "causes" the lift. Recommend a holdout/A-B test to settle causality.
- Mention what is not in the data (margin, cost, stock-outs).
