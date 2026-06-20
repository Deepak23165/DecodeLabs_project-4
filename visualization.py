import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Dataset for Data Analytics.xlsx")

print(df.head())
print(df.columns)


product_counts = (
    df["Product"]
    .value_counts()
    .head(10)
)




product_counts.plot(
    kind="bar"
)

plt.title(
    "Top 10 Ordered Products"
)

plt.xlabel(
    "Product"
)

plt.ylabel(
    "Orders"
)

plt.show()




df["PaymentMethod"]\
.value_counts()\
.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title(
    "Payment Methods"
)

plt.ylabel("")

plt.show()




df["Date"] = pd.to_datetime(
    df["Date"]
)

daily = (
    df.groupby(
        "Date"
    )["TotalPrice"]
    .sum()
)

daily.plot(
    kind="line"
)

plt.title(
    "Revenue Over Time"
)

plt.xlabel("Date")

plt.ylabel(
    "Revenue"
)

plt.show()




sales = (
    df.groupby(
        "Product"
    )["TotalPrice"]
    .sum()
)

sales\
.sort_values(
    ascending=False
)\
.head(10)\
.plot(
    kind="bar"
)

plt.title(
    "Revenue by Product"
)

plt.show()
