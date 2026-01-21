import pandas as pd

df = pd.read_csv("data/att.csv")


df = df.dropna(subset=["Participant Name"])

df["Joined at(beta)"] = pd.to_datetime(
    df["Joined at(beta)"], format="%I:%M:%S %p"
)

class_start_time = pd.to_datetime("1:00:00 pm", format="%I:%M:%S %p").time()

df["Late"] = df["Joined at(beta)"].dt.time > class_start_time
late_count = df.groupby("Participant Name")["Late"].sum()

most_late_student = late_count.idxmax()
most_late_count = late_count.max()

print("\n--- Late Count Per Student ---")
print(late_count)

print("\n--- Student Who Comes Late Most ---")
print("Name:", most_late_student)
print("Late Count:", most_late_count)
