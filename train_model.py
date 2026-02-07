import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("data/commute_data.csv")

def crowd_label(x):
    if x < 20:
        return 0
    elif x < 40:
        return 1
    return 2

df["crowd_level"] = df["passenger_count"].apply(crowd_label)

X = df[["hour", "day_of_week", "stop_id"]]
y = df["crowd_level"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved.")
