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

## Model results
| Model | Validation score | Notes |
|---|---|---|