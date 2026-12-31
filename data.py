from email import header

import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold,StratifiedKFold

def HAM10000():

    pixels = pd.read_csv('../../Data/ham10000/images/hmnist_28_28_L.csv')
    meta = pd.read_csv('../../Data/ham10000/images/HAM10000_metadata.csv')

    X_pixels = pixels.drop(columns="label") / 255.0
    Y= pixels["label"]
    X_meta = meta[["age", "sex", "localization"]]
    X= pd.concat([X_pixels, X_meta], axis=1)
    sgkf = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    train_indices, test_indices = next(sgkf.split(X, Y,groups=meta["lesion_id"]))
    X_train = X.iloc[train_indices].copy()
    X_test = X.iloc[test_indices].copy()
    Y_train = Y.iloc[train_indices].copy()
    Y_test = Y.iloc[test_indices].copy()
    median = X_train["age"].median()
    X_train["age"] = X_train["age"].fillna(median)
    X_test["age"] = X_test["age"].fillna(median)
    mean, std = X_train["age"].mean(), X_train["age"].std()
    X_train["age"] = (X_train["age"] - mean) / std
    X_test["age"] = (X_test["age"] - mean) / std
    X_train = pd.get_dummies(X_train, columns=["sex", "localization"], dtype="float32")
    X_test = pd.get_dummies(X_test, columns=["sex", "localization"], dtype="float32")
    X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

    return X_train, X_test, Y_train, Y_test

def Dermatology ():

    cols = [f"f{i}" for i in range(33)] + ["age", "label"]
    data = pd.read_csv('../../Data/dermatology/dermatology.data',
                       header= None, names=cols, na_values="?")
    X = data.drop(columns="label")
    Y= data["label"] - 1
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    train_indices, test_indices = next(skf.split(X, Y))
    X_train = X.iloc[train_indices].copy()
    X_test = X.iloc[test_indices].copy()
    Y_train = Y.iloc[train_indices].copy()
    Y_test = Y.iloc[test_indices].copy()
    median = X_train["age"].median()
    X_train["age"] = X_train["age"].fillna(median)
    X_test["age"] = X_test["age"].fillna(median)
    mean, std = X_train["age"].mean(), X_train["age"].std()
    X_train["age"] = (X_train["age"] - mean) / std
    X_test["age"] = (X_test["age"] - mean) / std

    return X_train, X_test, Y_train, Y_test


if __name__ == "__main__":
    for elem in HAM10000():
        print(elem.shape)
    for elem in Dermatology():
        print(elem.shape)
