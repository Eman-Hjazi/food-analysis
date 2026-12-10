---
applyTo: "**/*.py,**/*.ipynb"
---
# Code and data standards
- Never write to or edit anything under `data/raw/`. Save derived files to `reports/tables/` or another folder.
- After every `merge`, `drop`, `query` or filter, print the number of rows (and the total of `num_orders` when it matters). Use `validate="m:1"` on dimension joins and `assert` that rows and orders did not change.
- Define `RANDOM_STATE = 42` once at the top and pass it to every random operation.
- Use the English column names of the files (`center_id`, `meal_id`, `num_orders`, `checkout_price`, `base_price`, ...).
- Prefer pandas vectorised operations over loops; name derived columns in snake_case; keep functions short with a one-line docstring.
- Do not fill missing weeks with zeros. Do not delete outliers without a written reason in `docs/decisions_cleaning.md`.
- Charts: one message per chart, title states the finding, axis labels with units, saved to `reports/figures/` as PNG at 160 dpi or more.
- The notebook must run top to bottom without errors.
