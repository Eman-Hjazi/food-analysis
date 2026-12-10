# AGENTS.md — analysis-demand-food

Guidance for any AI coding assistant (GitHub Copilot, Claude, etc.) working in this repository.
The human owner is a data-analysis student; the client-facing language of reports and slides is **Arabic**, code and comments are **English**.

## 1. Project in one paragraph
A ready-meal delivery company runs a network of fulfilment centers. Raw materials are perishable and are ordered once a week by manager's estimate, so some centers waste food while others run out of meals. Marketing sends promo e-mails, features meals on the home page and changes prices, but nobody knows which of these raises demand or by how much. Our job is to **analyse the data, answer six client questions, and give at least three recommendations**, each backed by a number and a success KPI.

## 2. The six client questions
1. How does total weekly demand change from week to week?
2. Which categories and meals make most of the demand (80% rule)?
3. Which centers perform best, and does performance differ by center type?
4. Do e-mail promotions and home-page features raise demand, and by how much (statistically tested)?
5. What is the relationship between discount and demand?
6. Which meals have volatile demand and need a larger safety stock?

## 3. Data (`data/raw/`, never edited, never committed)
| File | Grain | Key columns |
|---|---|---|
| `train.csv` | one row per week × center × meal (145 weeks, 456,548 rows) | `id, week, week_start, week_end, center_id, meal_id, checkout_price, base_price, emailer_for_promotion, homepage_featured, num_orders` |
| `fulfilment_center_info.csv` | one row per center (77) | `center_id, city_code, region_code, center_type (A/B/C), op_area` |
| `meal_info.csv` | one row per meal (51) | `meal_id, category (14), cuisine (4)` |

Join: `train → center_info` on `center_id`, `train → meal_info` on `meal_id`, both many-to-one. **Row count and total orders must be identical before and after joining.**

Known data facts: no missing values or duplicates; ~25% of rows have `checkout_price > base_price`; about 40k week gaps inside the life of center-meal pairs (do **not** fill them with zeros); the project brief says there are no real dates, but `week_start/week_end` exist and follow the week number — use `week` as the key and dates for labels only. City/region codes are anonymised.

## 4. KPI definitions (use exactly these)
- Total orders = sum of `num_orders`; average weekly demand = mean of weekly totals.
- Revenue = `checkout_price * num_orders`.
- Average discount = `(base_price - checkout_price) / base_price` (can be negative; clip at 0 only for the elasticity analysis and say so).
- Promo share = share of rows with `emailer_for_promotion == 1` or `homepage_featured == 1`.
- Meal volatility (CV) = std / mean of the meal's weekly total orders over its lifetime.
- Promo effect = compare **the same meal in the same center** with vs without the offer (paired / fixed effects), never raw group means.

## 5. Repository layout
```
data/raw/            local only (git-ignored)
notebooks/           analysis.ipynb  (single source of every number)
reports/             report.md, report.pdf, results.json, figures/*.png, tables/*.csv
docs/                decisions_cleaning.md, skills_search.md, skills_testing.md
.github/skills/      promo-effect-test/, client-report-writer/
.github/instructions/ code-and-data.instructions.md, report-writing.instructions.md
```

## 6. Working rules
- Never modify files in `data/raw/`; write derived data elsewhere.
- After every merge or row-dropping step, print the row count (and orders total when relevant).
- Use `RANDOM_STATE = 42` for anything random (bootstrap, sampling, models).
- Every number in a report or slide must trace to a notebook cell; the notebook writes them to `reports/results.json`.
- Do not use the word "causes" (يسبب) without experimental evidence; write "is associated with" and list the confounders.
- Every report ends with a **Limits** section.
- Chart titles state the finding, not the topic. Save charts as PNG in `reports/figures/`.
- Run `jupyter nbconvert --to notebook --execute notebooks/analysis.ipynb --inplace` before committing and make sure there are no errors.

## 7. Skills and rules available
- Skills (`.github/skills/`): `promo-effect-test` (measure offer effect correctly), `client-report-writer` (write the client report/slides).
- Rules (`.github/instructions/`): code-and-data standards; report-writing standards.
