# Findings

## Data checks
| Finding | Evidence | Decision |
|---|---|---|
| No missing values | 3,333 non-null in all 20 columns | No filling needed |
| No duplicate rows | `duplicated().sum()` gives 0 | Nothing to remove |
| Two customers have 0 day minutes | Their day calls and charge are also 0 | Keep, they look real |
| Area code is a label | Only 3 values, stored as a number | Treat as a category |
| Charges repeat minutes | Day charge = day minutes x 0.17 | Decide after exploring |
| Classes are uneven | 2,850 of 3,333 stayed | Stratify the split |
| Stratified split worked | Train: 2,666 rows, 14.48% churn. Test: 667 rows, 14.54% churn | Keep this split (`random_state=42`) and explore the training set only |

## Exploration (training data only)
| Finding | Evidence | Decision |
|---|---|---|
| International plan customers leave more | 43.4% churn with the plan, 11.4% without | Keep |
| The highest bills carry half the churn | Bill above 68: 36.3% churn, 193 of 386 leavers | Add `Total charge` |
| Service calls matter most for low bills | Bill up to 57 and 4+ calls: 93% churn (81 of 87) | Try trees or a combined feature |
| Voicemail matters most for high bills | Bill above 68: 48.4% churn without the plan, 7.6% with it | Keep |
| Day and night call counts look weak | Leavers and stayers both average about 100 | Test with and without |

## Model results
Training data only. Model scores are averages from 5-fold cross-validation. The rules were scored on the whole training set.

| Model | Validation score | Notes |
|---|---|---|
| Always "stays" | F1 0.00 | Accuracy 85.5%, recall 0%. Shows that accuracy is misleading here |
| Simple rule: total bill above 68 | F1 0.42 | Precision 36%, recall 50% |
| Two combined rules | F1 0.62 | Precision 57%, recall 68%. Found in this same data, so probably optimistic |
| Logistic regression | F1 0.292 | Precision 56%, recall 20%. Too simple for the jumps and combinations |
| Logistic regression with `Region` | F1 0.290 | No improvement, so `Region` was dropped |
| Decision tree, depth 5 | F1 0.895 | Precision 97%, recall 83%. F1 falls to 0.747 without `Total charge` |
| Decision tree, no depth limit | F1 0.809 | Training F1 is 1.0, so it overfits |
| Random forest, 300 trees | F1 0.906 | Precision 99%, recall 84%. Hard to explain |
| **Tuned tree, depth 5, at least 10 per group** | **F1 0.907** | Precision 100%, recall 83%. Ties with the forest and is easier to explain |

## Final test (run once, 667 unseen customers)
| Model | F1 | Notes |
|---|---|---|
| Tuned tree, cut-off 0.5 | 0.934 | Precision 100%, recall 87.6%. Caught 85 of 97 leavers, no false alarms |
