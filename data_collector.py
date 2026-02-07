import pandas as pd
import numpy as np

np.random.seed(42)

rows = 1000
data = []

for i in range(rows):
    hour = np.random.randint(5, 23)
    stop_id = np.random.randint(1, 15)
    day = np.random.randint(0, 7)

    base = np.random.randint(5, 20)

    if 8 <= hour <= 10 or 17 <= hour <= 20:
        passengers = base + np.random.randint(20, 40)
    else:
        passengers = base + np.random.randint(0, 10)

    data.append([hour, day, stop_id, passengers])

df = pd.DataFrame(data, columns=[
    "hour", "day_of_week", "stop_id", "passenger_count"
])

df.to_csv("data/commute_data.csv", index=False)

print("Dataset created.")
