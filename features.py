charges = ["Total day charge", "Total eve charge", "Total night charge", "Total intl charge"]

def add_features(X):
    X = X.copy()
    X["Total charge"] = X[charges].sum(axis=1)
    return X.drop(columns=charges + ["State", "Area code"])