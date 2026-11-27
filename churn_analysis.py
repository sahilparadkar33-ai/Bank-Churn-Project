import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Customer-Churn-Records.csv")
print("Total customers:", len(df))
print("Churned customers:", int(df["Exited"].sum()))
print("Churn rate:", round(df["Exited"].mean() * 100, 2), "%")

rates = df.groupby("Geography")["Exited"].mean() * 100
print("\nCountry-wise churn rate (%):")
print(rates.round(2))
rates.plot(kind="bar", title="Customer Churn by Country")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.savefig("churn_chart.png")
plt.show()
