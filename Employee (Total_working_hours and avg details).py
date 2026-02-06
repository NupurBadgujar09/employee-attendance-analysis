import numpy as np
import pandas as pd

df = pd.read_csv("File_detail11.txt")
print(df)
print("\n")

type = df.dtypes[["Mon", "Tue", "Wed", "Thu", "Fri"]]
print(type)
print("\n")

df["total_hours"] = df[["Mon", "Tue", "Wed", "Thu", "Fri"]].sum(axis = 1)
result = df[["Name", "total_hours"]]
print(result)
print("\n")

df["total_avg"] = df[["Mon", "Tue", "Wed", "Thu", "Fri"]].mean(axis = 1)
result = df[["Name", "total_avg"]]
print(result)
print("\n")

df["Overtime"] = np.where(df["total_hours"] > 40, "Overtime", "NoOverTime")
timimg = df[["Name", "total_hours", "Overtime"]]
print(timimg)
