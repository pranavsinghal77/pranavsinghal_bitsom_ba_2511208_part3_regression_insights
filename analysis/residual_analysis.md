<!-- Author: Pranav Singhal | Student ID: BA2511208 | Course: Certification in Business Analytics with Gen & Agentic AI -->
# Residual Analysis - Part 3

I ran this residual analysis on my **final model** (the full multiple regression). I define **residual = actual monthly_sales − predicted_sales**, so a positive residual means the store sold **more** than my model expected (over-performer) and a negative one means **less** (under-performer).

## Top 5 Positive Residuals (model under-predicts these stores)
| store_id | month | store_type | region | footfall | marketing_spend | actual | predicted | residual |
|---|---|---|---|---|---|---|---|---|
| STR-1030 | 2025-02 | Residential | West | 8,434 | 57,360 | 820,519 | 711,514 | +109,005 |
| STR-1073 | 2025-03 | Residential | East | 8,300 | 56,737 | 813,317 | 717,191 | +96,126 |
| STR-1028 | 2025-04 | Mall | East | 4,063 | 52,758 | 713,611 | 619,076 | +94,535 |
| STR-1032 | 2025-01 | High Street | South | 10,396 | 61,541 | 914,544 | 820,523 | +94,021 |
| STR-1026 | 2025-04 | Mall | East | 2,414 | 32,267 | 625,514 | 534,181 | +91,333 |

## Top 5 Negative Residuals (model over-predicts these stores)
| store_id | month | store_type | region | footfall | marketing_spend | actual | predicted | residual |
|---|---|---|---|---|---|---|---|---|
| STR-1017 | 2025-03 | High Street | West | 9,628 | 79,346 | 685,379 | 839,622 | −154,243 |
| STR-1012 | 2025-01 | Residential | West | 5,145 | 138,856 | 595,468 | 723,437 | −127,969 |
| STR-1023 | 2025-02 | Mall | South | 5,400 | 141,540 | 627,172 | 748,085 | −120,913 |
| STR-1007 | 2025-02 | Mall | West | 8,927 | 172,416 | 800,452 | 901,948 | −101,496 |
| STR-1001 | 2025-04 | Residential | East | 9,431 | 56,857 | 658,920 | 759,622 | −100,702 |

## What These Residuals Mean in Business Terms
- **Over-performers (positive):** these stores convert footfall and modest marketing into more sales than peers - STR-1030 and STR-1073 (both Residential) and the two East-region Malls (STR-1028, STR-1026) sell well even on low traffic. They are candidates to study for **best practices** (merchandising, staff quality, local demand) that could be replicated elsewhere.
- **Under-performers (negative):** several of these spent **heavily on marketing** (STR-1007 ₹172K, STR-1023 ₹142K, STR-1012 ₹139K) yet under-delivered - a sign of **low marketing ROI / wasted spend** at those locations. STR-1017 had high footfall but weak sales, suggesting a **conversion problem** (pricing, stockouts, or service) rather than a traffic problem.

## Under-/Over-Prediction Patterns
- The biggest **negative** residuals skew toward **West region** and **high-marketing-spend** stores - the model (which rewards marketing spend linearly) over-credits spend that isn't converting there. This hints at **diminishing returns on marketing** the linear model can't capture.
- Several **Residential** over-performers exceed predictions even though the Residential dummy is negative - meaning a few Residential stores buck the format average and shouldn't all be treated as low-potential.
- Overall the residuals are reasonably symmetric (largest ≈ ±15% of sales), consistent with a sound model, but the spend-related misses argue for adding a marketing-efficiency or diminishing-returns term in future work.
