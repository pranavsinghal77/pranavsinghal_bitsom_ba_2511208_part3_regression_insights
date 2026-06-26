<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Model Equations - Part 3

## Dummy Variable Approach
I encoded two categorical variables as dummies using the **drop-one (reference category)** method to avoid the dummy-variable trap (perfect multicollinearity from including every category plus an intercept):

- **store_type** → reference = **High Street**. Dummies: `Mall`, `Residential`, `Airport`. Each coefficient is the sales difference of that store type **versus a High Street store**, holding other variables constant.
- **region** → reference = **East**. Dummies: `North`, `South`, `West` (I kept these in the workbook but did not retain them in the final model, since region added little once store type and footfall were included).

I chose High Street and East as my references because they are common baseline formats/regions, which makes the comparisons intuitive for leadership.

## Simple Regression Equations
1. `monthly_sales = 446,411 + 35.68 × footfall`  (R² = 0.736)
2. `monthly_sales = 560,777 + 2.13 × marketing_spend`  (R² = 0.167)
3. `monthly_sales = 400,551 + 16,984 × staff_count`  (R² = 0.652)

## Multiple Regression Equation (Final Model)
```
monthly_sales = 122,763
              + 28.73  × footfall
              + 1.15   × marketing_spend
              + 2,745  × staff_count
              - 62,890 × avg_discount_pct
              + 3,036  × inventory_availability_pct
              + 11,185 × (store_type = Mall)
              - 17,464 × (store_type = Residential)
              + 21,258 × (store_type = Airport)
```
R² = 0.824, Adjusted R² = 0.820, n = 320.

## Coefficient Explanations (business language)
- **Intercept (₹122,763):** baseline sales for a High-Street store when all numeric drivers are zero - not literally meaningful, just the anchor.
- **footfall (+28.7):** each additional monthly visitor is associated with ~₹29 more sales. The single biggest, most reliable driver (p ≈ 10⁻²⁵).
- **marketing_spend (+1.15):** every ₹1 of marketing is associated with ~₹1.15 of sales - roughly break-even-plus on the top line, highly significant.
- **staff_count (+2,745):** each extra staff member adds ~₹2,745 sales, but it overlaps heavily with footfall (VIF ≈ 6.4), so interpret cautiously.
- **inventory_availability_pct (+3,036):** each percentage point of product availability adds ~₹3,036 - keeping shelves stocked clearly pays.
- **avg_discount_pct (−62,890):** higher discounting is associated with *lower* sales, but it is only marginally significant (p ≈ 0.087) - treat as a weak signal, not a proven effect.
- **store_type dummies:** Airport stores sell ~₹21,258 more and Residential ~₹17,464 less than an equivalent High-Street store; Mall is +₹11,185 but only marginal (p ≈ 0.088).

## Reference Categories
store_type → **High Street**; region → **East**.

## Final Model Selected & Why
I selected the **full multiple regression** as my final model. It explains 82% of sales variance (vs 74% for the best single-variable model), keeps every retained driver interpretable, and isolates the independent contribution of footfall, marketing, inventory, and store format. I preferred it over the more parsimonious variant because dropping the marginal terms barely changed adjusted R² while losing useful store-format context for leadership.
