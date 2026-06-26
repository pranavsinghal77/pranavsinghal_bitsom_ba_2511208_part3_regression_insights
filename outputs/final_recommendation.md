<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Final Recommendation - Part 3: Drivers of Monthly Store Sales

## Which factors are most strongly associated with monthly sales?
In order of strength and reliability (final multiple regression, R² = 0.82):
1. **Footfall** - by far the dominant driver (+₹28.7 per visitor; explains 74% of sales on its own; p ≈ 10⁻²⁵).
2. **Marketing spend** - consistent positive effect (+₹1.15 per ₹1 spent; p ≈ 10⁻¹⁷).
3. **Inventory availability** - each +1 pp of availability adds ~₹3,036 (p ≈ 10⁻¹⁰).
4. **Store format** - Airport stores out-sell, Residential under-sell a comparable High-Street store.
5. **Staff count** - positive but overlaps with footfall (treat as supporting, not independent).

## Which variables should leadership focus on?
- **Drive footfall** (location, catchment, promotions that pull traffic) - the highest-leverage action.
- **Protect inventory availability** - a controllable, statistically strong lever with clear operational levers (replenishment, supply chain).
- **Keep investing in marketing** but measure ROI store-by-store (see risks).

## Which variables should NOT be over-interpreted?
- **avg_discount_pct** (negative, p=0.087) - only marginally significant; do **not** conclude "discounts destroy sales." It may reflect that struggling stores discount more, not that discounts cause low sales.
- **staff_count** - significant but collinear with footfall (VIF≈6.4); adding staff without traffic is unlikely to manufacture sales.
- **customer_rating / competitor_distance** - weak correlations; not dependable predictors here.

## Recommended Business Action
I recommend prioritising **footfall growth and inventory availability** as the primary sales levers, and **auditing marketing efficiency** rather than simply increasing spend - my residual analysis shows several high-spend stores badly under-deliver (likely diminishing returns / poor local ROI). I would study the consistent over-performers (e.g., STR-1030, STR-1073, East-region Malls) to codify and replicate what they do well, and review the chronic under-performers (STR-1017, STR-1007) for conversion issues like stockouts, pricing, or service.

## Risks & Limitations Leadership Should Keep in Mind
- **Association, not causation:** the model quantifies relationships, not guaranteed cause-and-effect. Raising a predictor won't necessarily move sales by its coefficient.
- **Collinearity** (footfall ↔ staff) blurs individual effects.
- **Linear/additive form** misses diminishing returns and interactions - especially relevant for marketing spend.
- **Observational, short-window data** (320 store-months); omitted factors (local economy, pricing, seasonality, brand) may drive results.

## Why Regression Shows Association but Not Causation
Regression finds patterns of co-movement after controlling for the included variables, but it cannot rule out **reverse causality** (good stores both staff up and sell more), **omitted variables** (an affluent catchment lifts footfall *and* sales), or **selection effects**. Proving causation requires a controlled experiment (e.g., randomly varying marketing or staffing across comparable stores) - which is exactly the kind of A/B test demonstrated in Part 2. Until then, these coefficients are strong, decision-useful **signals**, not proof.
