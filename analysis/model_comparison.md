<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Model Comparison - Part 3

I compared my three simple models against the full multiple model on R², adjusted R², AIC, and which variables stayed significant. The table below summarises what I found.

| Model | Variables | R² | Adj R² | AIC | Significant vars (p<0.05) | Business usefulness |
|---|---|---|---|---|---|---|
| Simple 1 | footfall | 0.736 | 0.735 | 7876.6 | footfall | Footfall alone explains 74% of sales - the dominant lever |
| Simple 2 | marketing_spend | 0.167 | 0.165 | 8244.5 | marketing_spend | Marketing matters but explains only 17% by itself |
| Simple 3 | staff_count | 0.652 | 0.651 | 7965 | staff_count | Staffing tracks sales but overlaps with footfall |
| **Multiple (full)** | footfall, marketing_spend, staff_count, avg_discount_pct, inventory_availability_pct, store_type | **0.824** | **0.820** | **7761.1** | footfall, marketing_spend, staff_count, inventory, Residential, Airport | **Best model - 82% explained, each driver isolated** |

## Discussion
- **Explanatory power:** the multiple model lifts R² from 0.736 (best simple model) to 0.824 and has the lowest AIC, confirming the added predictors earn their place rather than just inflating R².
- **Significant variables:** footfall (p≈10⁻²⁵), marketing_spend (p≈10⁻¹⁷), and inventory_availability_pct (p≈10⁻¹⁰) are unambiguously strong. staff_count is significant (p=0.03) but collinear with footfall (VIF≈6.4). avg_discount_pct (p=0.087) and the Mall dummy (p=0.088) are weak/marginal.
- **Business usefulness:** the multiple model is the decision tool - it tells leadership which levers move sales *independently*. The simple models are useful only to show footfall's outsized role and marketing's modest standalone power.
- **Multicollinearity:** footfall and staff_count both have VIF≈6.4 (the rest ≈1.0). They carry overlapping information (more staff where more shoppers come). The model is fine for explanation, but the staff coefficient should not be read as a clean causal "add staff → get sales" lever.

## Limitations of the Models
- Linear, additive form only - no interactions or non-linear effects (e.g., diminishing returns on marketing) are captured.
- Association, not causation: the data is observational, so coefficients reflect correlation given the other variables, not guaranteed cause-and-effect.
- 320 store-months over a short window; omitted factors (local economy, pricing, brand, weather) may drive both predictors and sales.
- Footfall/staff collinearity blurs their individual contributions.
