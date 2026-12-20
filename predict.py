import joblib
import pandas as pd
from features import add_features

model = joblib.load("churn_model.joblib")

customer = pd.DataFrame([{
    "State": "NY", "Account length": 100, "Area code": 415,
    "International plan": "No", "Voice mail plan": "Yes", "Number vmail messages": 25,
    "Total day minutes": 280.0, "Total day calls": 100, "Total day charge": 47.60,
    "Total eve minutes": 220.0, "Total eve calls": 100, "Total eve charge": 18.70,
    "Total night minutes": 200.0, "Total night calls": 100, "Total night charge": 9.00,
    "Total intl minutes": 10.0, "Total intl calls": 4, "Total intl charge": 2.70,
    "Customer service calls": 1,
}])

for column in ["International plan", "Voice mail plan"]:
    if not customer[column].isin(["Yes", "No"]).all():
        raise ValueError(f"{column} must be 'Yes' or 'No'")

risk = model.predict_proba(add_features(customer))[0, 1]
print(f"Risk of leaving: {risk:.0%}")
print("Call this customer" if risk >= 0.5 else "No call needed")