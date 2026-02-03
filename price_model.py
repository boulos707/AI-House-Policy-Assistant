import pandas as pd
from sklearn.linear_model import LinearRegression

def train_model():
    df = pd.read_csv("data/house_data.csv")

    X = df.drop("price", axis=1)
    y = df["price"]

    model = LinearRegression()
    model.fit(X, y)

    return model, X.columns


def predict_price(model, columns, data):
    df = pd.DataFrame([data], columns=columns)
    return model.predict(df)[0]
