import pandas as pd


def remove_missing(df):
    return df.dropna()


def feature_target_split(df):

    X = df.drop("Class", axis=1)

    y = df["Class"]

    return X, y
