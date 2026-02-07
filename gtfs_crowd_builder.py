import pandas as pd

print("Loading GTFS files...")

stops = pd.read_csv("data/gtfs/stops.txt")
stop_times = pd.read_csv("data/gtfs/stop_times.txt")

print("Computing stop activity...")

activity = stop_times.groupby("stop_id").size().reset_index(name="trip_count")

df = stops.merge(activity, on="stop_id", how="left")
df["trip_count"] = df["trip_count"].fillna(0)

def crowd_label(x):
    if x < 50:
        return 0
    elif x < 150:
        return 1
    return 2

df["crowd_level"] = df["trip_count"].apply(crowd_label)

df = df[[
    "stop_id",
    "stop_name",
    "stop_lat",
    "stop_lon",
    "trip_count",
    "crowd_level"
]]

df.to_csv("data/gtfs_stop_crowd.csv", index=False)

print("Created data/gtfs_stop_crowd.csv")
