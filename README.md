# Telco Churn Prediction

Predicting which telecom customers are likely to leave, so the company can act before they go.

This is a learning project that works through each stage of a machine learning project, from framing the problem to saving a model and using it.

**Result:** on 667 customers it had never seen, the final model caught 85 of the 97 who left, with no false alarms (F1 0.934). The data may be simulated, so see [Limitations](#limitations) before reading too much into that.

## The problem

When a customer leaves, it is called churn. In this dataset, 483 of 3,333 customers left, which is about 1 in 7.

Keeping a customer usually costs less than winning a new one, but offering everyone a discount would waste money on people who were staying anyway. A retention team needs to know who to contact.

| Part | In this project |
|---|---|
| Input | Customer details such as plans, usage and customer service calls |
| Output | `Churn`: True if the customer left, False if they stayed |
| Task | Supervised learning, binary classification |
| User | A retention team choosing who to contact |

## Results

Models were compared using F1, which balances precision (how many flagged customers really left) and recall (how many leavers were caught). Accuracy is misleading here: always predicting "stays" is 85.5% accurate but finds nobody.

| Approach | Precision | Recall | F1 |
|---|---|---|---|
| Always "stays" | 0% | 0% | 0.00 |
| Simple rule: total bill above 68 | 36% | 50% | 0.42 |
| Logistic regression | 56% | 20% | 0.29 |
| Random forest | 99% | 84% | 0.906 |
| **Tuned decision tree (chosen)** | 100% | 83% | **0.907** |

The model scores are averages from 5-fold cross-validation on the 2,666 training customers. The rule was scored on the same customers.

The tree was chosen because it matches the random forest and is easier to explain. It was then tested once on the 667 customers kept aside:

| | Predicted to stay | Predicted to leave |
|---|---|---|
| **Stayed** (570) | 570 | 0 |
| **Left** (97) | 12 | 85 |

## What is linked to leaving

- **High bills without a voicemail plan.** In the training data, 48% of customers with a bill above 68 and no voicemail plan left, against 8% of those with the plan.
- **Low bills with many service calls.** Of the 87 customers with a bill up to 57 and 4 or more customer service calls, 81 left.
- **An international plan.** 43% of customers with the plan left, against 11% without it.

The total bill, created by adding the four charge columns, is the feature the model relies on most. More detail is in [findings.md](findings.md).

## Limitations

- **The data may be simulated.** Its patterns are unusually tidy, so expect lower scores on real customers.
- **There are no dates.** It is not clear whether usage was recorded before each customer decided to leave. A real company would need to check this before relying on the model.
- **The patterns are not causes.** They show what is linked to leaving, not why customers leave.

## Run it

You need Python, Windows PowerShell and an editor that runs notebooks, such as VS Code.

1. Set up the environment from the project folder. The first run creates `.venv` and installs the packages:

   ```powershell
   .\start.ps1
   ```

2. Open `modelling.ipynb`, choose the `.venv` kernel and run every cell. This trains the model and saves it as `churn_model.joblib`, which is not stored in the repo.

3. Score the example customer. Edit the values in `predict.py` to try a different one:

   ```powershell
   python predict.py
   ```

## Project files

| File | Purpose |
|---|---|
| `model.py` | Loads and combines the data, then makes the training and test split |
| `explore.ipynb` | Explores the training data |
| `features.py` | Creates the features, shared by the notebook and `predict.py` |
| `modelling.ipynb` | Compares the models, runs the final test and saves the model |
| `predict.py` | Predicts the risk of leaving for one customer |
| `findings.md` | What was found and decided along the way |
| `data/` | The two source files, downloaded from Kaggle |
