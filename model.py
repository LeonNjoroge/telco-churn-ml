import pandas as pd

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
    print(data.duplicated().sum())

    
get_data_overview(full_data)

