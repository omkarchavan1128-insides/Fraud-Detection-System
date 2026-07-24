import pandas as pd


def predict_transaction(model, scaler, input_data):
    """
    Predict a single transaction.

    input_data must be a dictionary.
    """

    df = pd.DataFrame([input_data])

    scaled = scaler.transform(df)

    prediction = model.predict(scaled)[0]

    probability = model.predict_proba(scaled)[0][1]

    return prediction, probability
