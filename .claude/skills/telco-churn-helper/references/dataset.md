# Dataset

Telecom customer data downloaded from Kaggle. Each row appears to be one customer. This is not the widely used IBM Telco dataset with about 7,000 rows, so examples written for that one will not match.

| File | Rows | Columns |
|---|---|---|
| `data/churn-bigml-80.csv` | 2,666 | 20 |
| `data/churn-bigml-20.csv` | 667 | 20 |

`model.py` combines them into 3,333 rows, ignoring the supplied split.

## Columns

| Column | Notes |
|---|---|
| `Churn` | **Target.** True or False; 483 customers left (14.5%) and 2,850 stayed |
| `State` | Text, 51 values, about 65 customers each on average |
| `Area code` | Stored as a number, but a label with 3 values: 408, 415 and 510 |
| `International plan`, `Voice mail plan` | Text, Yes or No |
| `Account length` | Whole number, 1 to 243; the unit is not stated in the files |
| `Number vmail messages` | 0 for customers with no voicemail plan |
| `Total day / eve / night / intl minutes` | Usage in minutes |
| `Total day / eve / night / intl calls` | Number of calls |
| `Total day / eve / night / intl charge` | Minutes multiplied by a fixed rate: about 0.17, 0.085, 0.045 and 0.27 |
| `Customer service calls` | Whole number, 0 to 9; most customers made 2 or fewer |

## Known points

- There are no missing values.
- Two customers have 0 day minutes, calls and charge. They look real.
- Each charge column repeats its minutes column, so the pair adds no extra information.

## Limits

- There are no dates, so it is not clear when customers left or whether the usage figures were recorded before they did. The project cannot test predictions on a later time period.
- Costs for a missed customer or a wasted offer are not included and must be assumed.

Patterns linking columns to `Churn` are left out on purpose, so that Leon can find them in the training data during stage 5.
