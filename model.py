import pandas as pd

from sklearn.model_selection import train_test_split

# combine 2 data sets into single dataset with continuous index
full_data = pd.concat([pd.read_csv("./data/churn-bigml-80.csv"), pd.read_csv("./data/churn-bigml-20.csv")],ignore_index=True)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)


# get data around the data iteslf ( Data confirmed as clean)

def get_data_overview(data):
    data.info()                                  # types and missing values, all 20 columns
    print(data.describe())                       # number columns
    print(data.describe(exclude="number"))       # text and True/False columns
    # Count the duplicates with full_data.duplicated().sum().
    print("Duplicates:",data.duplicated().sum())

### Turn off get data function
#get_data_overview(full_data)


# Split the data into training and testing sets ( Stratified by churn column) 

def run_stratified_split(data):
    X = data.drop(columns=["Churn"])
    y = data["Churn"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    return X_train, X_test, y_train, y_test

X_train, X_test, y_train, y_test = run_stratified_split(full_data)

print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)

print(y_train.value_counts(normalize=True))
print(y_test.value_counts(normalize=True))