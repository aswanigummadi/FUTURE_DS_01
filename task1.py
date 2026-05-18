import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("SampleSuperstore.csv")

print(df.head())

print("Total Sales:", df["Sales"].sum())

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

region_sales.plot(kind="bar")

plt.title("Sales by Region")

plt.xlabel("Region")

plt.ylabel("Sales")

plt.show()
