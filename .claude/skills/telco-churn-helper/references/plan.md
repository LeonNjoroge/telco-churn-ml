# Project plan and progress

Last updated: 2026-12-20

## Goal

Predict which customers are likely to leave, then use the same model to decide who to contact on a limited budget and to explore what is linked to leaving. The wider aim is for Leon to practise every stage of a real ML project.

## Current position

**Finishing stage 3, then stage 4.**

Next steps:

1. Record the duplicate count in `findings.md` (`model.py` already prints it).
2. Create `X` (everything except `Churn`) and `y` (`Churn`).
3. Do the stratified split, then check the shapes and the churn rate in `y_train` and `y_test`. Expect 2,666 and 667 rows, with about 14.5% churn in each.
4. Optional experiment: split with five different `random_state` values, with and without `stratify`, and compare the test churn rates.

## Stages

| # | Stage | Status | Done when |
|---|---|---|---|
| 1 | Frame the problem | Partly done | The target, user, costlier mistake and metric are written down |
| 2 | Get the data | Done | It loads, and the meaning of a row is clear |
| 3 | Clean the basics | Nearly done | Missing values, types and duplicates are checked |
| 4 | Split | Next | The stratified split is made and checked |
| 5 | Explore (training data only) | To do | Likely useful features and problems are listed in `findings.md` |
| 6 | Baseline | To do | A `DummyClassifier` score is recorded |
| 7 | Preprocess and engineer features | To do | Every step that learns from data is inside a `Pipeline` |
| 8 | Train, compare and tune | To do | A model is chosen by cross-validation |
| 9 | Final test | To do | One test score is reported beside the baseline |
| 10 | Save, use and document | To do | The saved pipeline predicts for a new customer, and a README explains the project |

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
| Treat `Area code` as a category | It is a label with 3 values, not a quantity |
| Keep findings in one `findings.md` | It records conclusions and reasons; code can regenerate raw statistics |

## Open questions for Leon

- Which mistake is worse: missing a customer who leaves, or contacting one who would have stayed?
- Would 86% accuracy be impressive here? (2,850 of 3,333 customers stayed.)
- Which metric should choose the model?
- Will exploration happen in a notebook or stay in `model.py`? A notebook was recommended.
- Does the dataset's licence on Kaggle allow the data files to be in a public repo?
