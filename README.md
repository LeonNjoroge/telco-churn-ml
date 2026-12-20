# Telco Churn Prediction

Predicting which telecom customers are likely to leave, so the company can act before they go.

This is a learning project that works through each stage of a machine learning project, from framing the problem to saving a model. **It is in progress: no model has been trained yet.**

## The problem

When a customer leaves, it is called churn. In this dataset, 483 of 3,333 customers left, which is about 1 in 7.

Keeping a customer usually costs less than winning a new one, but offering everyone a discount would waste money on people who were staying anyway. A retention team needs to know who to contact.

| Part | In this project |
|---|---|
| Input | Customer details such as plans, usage and customer service calls |
| Output | `Churn`: True if the customer left, False if they stayed |
| Task | Supervised learning, binary classification |
| User | A retention team choosing who to contact |

Once the model works, it will be used to explore two more questions:

1. Who should be contacted when the budget is limited?
2. What is linked to customers leaving?

## Data

The data comes from Kaggle as two CSV files in `data/`, with 20 columns each. The project combines them into one dataset of 3,333 customers and makes its own training and test split.

The data has no dates, so it is not clear whether usage was recorded before each customer decided to leave. A real company would need to check this before relying on the model. Any patterns found show what is linked to leaving, not what causes it.

## Run it

You need Python and Windows PowerShell. From the project folder:

```powershell
.\start.ps1
python model.py
```

The first run of `start.ps1` creates a virtual environment and installs the packages in `requirements.txt`.

## Project files

| File | Purpose |
|---|---|
| `model.py` | Loads, combines and checks the data |
| `findings.md` | What was found and decided along the way |
| `data/` | The two source files |
