import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

unemployment = pd.read_csv("data/UNRATE.csv")
cpi = pd.read_csv("data/CPIAUCSL.csv")

unemployment.columns = ["date", "unemployment"]
cpi.columns = ["date", "cpi"]

unemployment["date"] = pd.to_datetime(unemployment["date"])
cpi["date"] = pd.to_datetime(cpi["date"])

data = unemployment.merge(cpi, on="date")

data["inflation"] = data["cpi"].pct_change(12) * 100

data = data[data["date"] >= "2000-01-01"]
data = data.dropna()

data.plot.scatter(x="unemployment", y="inflation", title="U.S. Unemployment Rate Vs Inflation")

regression = linregress(data["unemployment"], data["inflation"])

x = data["unemployment"]
y = regression.intercept + regression.slope * x

plt.plot(x, y, color="red")

print("Slope:", regression.slope)
print("Intercept:", regression.intercept)
print("R-squared", regression.rvalue**2)
print("P-value:", regression.pvalue)

plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Inflation Rate (%)")

# Analysis without COVID period

data_no_covid = data[(data["date"] < "2020-03-01") | (data["date"] > "2021-12-01")]

data_no_covid.plot.scatter(x="unemployment", y="inflation", title="U.S. Unemployment Rate Vs Inflation Without COVID")

regression_no_covid = linregress(data_no_covid["unemployment"], data_no_covid["inflation"])

x_no_covid = data_no_covid["unemployment"]
y_no_covid = regression_no_covid.intercept + regression_no_covid.slope * x_no_covid

plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Inflation Rate (%)")
plt.plot(x_no_covid, y_no_covid, color="purple")

print("Slope without COVID:", regression_no_covid.slope)
print("R-squared without COVID:", regression_no_covid.rvalue ** 2)
print("P-value without COVID", regression_no_covid.pvalue)

plt.show()