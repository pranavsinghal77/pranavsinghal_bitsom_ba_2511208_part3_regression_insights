# Part 3 - Regression-Based Business Insights & Model Interpretation

| | |
|---|---|
| **Author** | Pranav Singhal |
| **Student ID** | BA2511208 |
| **Student Code** | bitsom_ba_2511208 |
| **Course** | Certification in Business Analytics with Gen & Agentic AI |
| **Submission** | Part 3 of 4 - `pranavsinghal_bitsom_ba_2511208_part3_regression_insights` |

> **Originality & Academic Integrity Declaration**
> This submission is my own original work, produced specifically for this assignment from the provided `business_regression_data.xlsx` dataset. The variable selection, regression models, dummy-variable design, model comparison, residual analysis, and recommendations were carried out and verified by me. I understand and can explain every output presented here. No part of this work has been copied from another student or any external source. Any analytical tooling was used only to support work that I personally reviewed and validated. - *Pranav Singhal (BA2511208)*

## Business Problem Summary
A retail chain's leadership wants to know **what drives monthly store sales** so they can decide where to invest - marketing, inventory, staffing, discounting, or particular store types/regions. This project uses simple and multiple linear regression to identify the factors most strongly associated with `monthly_sales` and turns the results into a business recommendation.

## Dataset Description
`data/business_regression_data.xlsx` - 320 store-months × 14 columns covering store id, month, region, store type, marketing spend, footfall, average discount, staff count, inventory availability, competitor distance, holiday flag, customer rating, monthly sales, and monthly profit.

## Dependent & Independent Variables
- **Dependent (Y):** `monthly_sales`.
- **Numerical independents:** marketing_spend, footfall, avg_discount_pct, staff_count, inventory_availability_pct, competitor_distance_km, customer_rating.
- **Categorical independents:** region, store_type, holiday_flag.
- **Cleaning/transformation:** median-imputed `competitor_distance_km` (6 missing) and `customer_rating` (8 missing); created dummy variables for `store_type` and `region`.
- **Low-value variables:** customer_rating and competitor_distance_km correlate weakly with sales and were not retained in the final model.

## Regression Approach
I ran three simple regressions (footfall, marketing_spend, staff_count) and one multiple regression combining the numeric drivers with `store_type` dummies. I compared the models on R², adjusted R², AIC, and coefficient significance, then analysed residuals on the final model. I built everything in `analysis/regression_workbook.xlsx` using statsmodels OLS, mirroring Excel's Regression tool.

## Dummy Variable Approach
`store_type` reference = **High Street** (dummies Mall/Residential/Airport); `region` reference = **East**. Drop-one encoding avoids the dummy-variable trap. Detail in `outputs/model_equations.md`.

## Model Comparison Summary
| Model | R² | Adj R² | Verdict |
|---|---|---|---|
| Simple: footfall | 0.736 | 0.735 | Strongest single driver |
| Simple: marketing_spend | 0.167 | 0.165 | Weak alone |
| Simple: staff_count | 0.652 | 0.651 | Collinear with footfall |
| **Multiple (full)** | **0.824** | **0.820** | **Selected** |

## Final Model Selected
`monthly_sales = 122,763 + 28.7·footfall + 1.15·marketing_spend + 2,745·staff_count − 62,890·avg_discount_pct + 3,036·inventory_availability_pct + store_type dummies` (R²=0.82). Significant drivers: footfall, marketing_spend, inventory_availability, staff_count, and Residential/Airport store types.

## Business Recommendation
Focus on **footfall and inventory availability** (strongest, controllable levers) and **audit marketing ROI** rather than blindly increasing spend - high-spend under-performers reveal diminishing returns. Don't over-interpret discounts (marginal) or staff_count (collinear). Full detail in `outputs/final_recommendation.md`; regression shows association, not causation.

## Assumptions & Limitations
Median imputation for two fields; linear/additive form (no interactions or diminishing returns); footfall–staff collinearity (VIF≈6.4); observational, short-window data. Coefficients are decision-useful signals, not proof of cause.

## Repository Structure
```
part3_regression_insights/
├── data/        business_regression_data.xlsx
├── analysis/    regression_workbook.xlsx, model_comparison.md, residual_analysis.md
├── outputs/     regression_summary.xlsx, final_recommendation.md, model_equations.md
├── screenshots/ simple_regression_output.png, multiple_regression_output.png, residuals_preview.png, model_comparison_preview.png, actual_vs_predicted.png
└── README.md
```

## Screenshots Included
Simple regression output, multiple regression output, residuals preview, model comparison preview, and an actual-vs-predicted scatter.

## Reproducibility (run the code yourself)
I built this in **`code/Part3_Regression.ipynb`** (Jupyter via Anaconda). To reproduce it, open the notebook and choose **Kernel → Restart & Run All**. It reads `data/business_regression_data.xlsx`, rebuilds `regression_workbook.xlsx` and `regression_summary.xlsx`, and fits the OLS models (statsmodels) live. The final line prints `simple footfall R2=0.736; multiple R2=0.824 (adj 0.820); VIF footfall=6.39`. The regression-output screenshots in `screenshots/` are my own captures of the statsmodels results and the Excel sheets. A plain-Python version (`code/run_regression.py`) is included too.
