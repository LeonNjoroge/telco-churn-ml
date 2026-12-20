# Project plan and progress

Last updated: 2026-12-21

## Goal

Predict which customers are likely to leave, then use the same model to decide who to contact on a limited budget and to explore what is linked to leaving. The wider aim is for Leon to practise every stage of a real ML project.

## Current position

**All 10 stages are done.** The model is saved as `churn_model.joblib`, and `predict.py` uses it to score a new customer. Exploration is in `explore.ipynb`; the baseline, features, models and final test are in `modelling.ipynb`.

Final test (run once, do not repeat to tune): F1 0.934, precision 100%, recall 87.6%, accuracy 98.2% on 667 customers. It caught 85 of 97 leavers with no false alarms. The cross-validated F1 was 0.907, so the model holds up on new data. `final_model` is a decision tree with `max_depth=5`, `min_samples_leaf=10` and the default cut-off of 0.5.

Cautions: the data may be simulated because its patterns are so tidy, and it has no dates, so leakage over time cannot be ruled out.

Optional next steps:

1. Add the dataset's Kaggle link to `README.md` and check its licence.
2. Group customers with K-means, to practise unsupervised learning.
3. Start a new project with missing values and dates, which this dataset does not have.

## Stages

| # | Stage | Status | Done when |
|---|---|---|---|
| 1 | Frame the problem | Done | The target, user, costlier mistake and metric are written down |
| 2 | Get the data | Done | It loads, and the meaning of a row is clear |
| 3 | Clean the basics | Done | Missing values, types and duplicates are checked |
| 4 | Split | Done | The stratified split is made and checked |
| 5 | Explore (training data only) | Done | Likely useful features and problems are listed in `findings.md` |
| 6 | Baseline | Done | A `DummyClassifier` score is recorded |
| 7 | Preprocess and engineer features | Done | Every step that learns from data is inside a `Pipeline` |
| 8 | Train, compare and tune | Done | A model is chosen by cross-validation |
| 9 | Final test | Done | One test score is reported beside the baseline |
| 10 | Save, use and document | Done | The saved pipeline predicts for a new customer, and a README explains the project |

## What each remaining stage involves

**4. Split.** Concept: stratified sampling keeps the same class mix in both parts.

**5. Explore.** Compare churn rates across categories, and compare the number columns for customers who left and stayed. Check which columns repeat each other. Leon decides what to do with the charge columns, `State` and `Area code`. Concepts: correlation, outliers, redundant features.

**6. Baseline.** Score a model that always predicts "stays", using accuracy, precision, recall and F1. Concept: why accuracy misleads when classes are uneven.

**7. Preprocess.** One-hot encode the categories, scale the numbers, and try one or two new features. Use `ColumnTransformer` and `Pipeline`. Concepts: encoding, scaling, leakage.

**8. Train, compare and tune.** Start with logistic regression, then a decision tree, then a random forest. Compare training and validation scores. Try `class_weight="balanced"`. Tune the best model with `GridSearchCV`. Concepts: overfitting, cross-validation, tuning.

**8b. Choose a threshold.** Use predicted probabilities from cross-validation on the training data, with assumed costs for a missed leaver and a wasted offer. This answers "who should we contact?" Concepts: precision-recall trade-off, the cost of mistakes.

**9. Final test.** Use the test set once, with the model and threshold already fixed. Show the confusion matrix.

**9b. Explain the model.** Use coefficients and permutation importance. Concept: a pattern linked to leaving is not proof of its cause.

**10. Save, use and document.** Save the whole pipeline with `joblib`, reload it and predict for a new customer.

**Optional extras.** Group customers with K-means, or blank out some values on purpose to practise filling missing data.

## Decisions made

| Decision | Reason |
|---|---|
| Make churn classification the core project | It covers the most stages and has a ready-made target |
| Combine the two supplied files and split again | To practise stratified sampling |
| Keep the two customers with 0 day minutes | Their day calls and charge are also 0, so they look real |
| Drop `Area code` | Churn is 14% to 15% in all three, and every state uses all three codes |
| Drop `State` and `Region` | `State` groups are too small to trust; `Region` did not improve F1 (0.290 with it, 0.292 without) |
| Compare models with F1, and report precision and recall beside it | Accuracy misleads here: always "stays" scores 85.5% |
| Lean towards fewer false alarms when choosing the threshold | Leon's view: an offer does not guarantee that a customer stays |
| Replace the four charge columns with `Total charge` | They repeat the minutes, while the total separates leavers better |
| Use a cut-off of 0.5 | On the training data, lower cut-offs add false alarms and catch at most 5 more leavers |
| Use the tuned decision tree | It ties with the random forest and is easier to explain |
| Keep findings in one `findings.md` | It records conclusions and reasons; code can regenerate raw statistics |

## Open questions for Leon

- Does the dataset's licence on Kaggle allow the data files to be in a public repo?
