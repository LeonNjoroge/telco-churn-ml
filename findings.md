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
| Model | Validation score | Notes |
|---|---|---|