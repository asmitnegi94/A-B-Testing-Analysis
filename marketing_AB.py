import pandas as pd
from scipy.stats import norm
df = pd.read_csv("marketing_AB.csv")
ad = df[df["test group"] == "ad"]
psa = df[df["test group"] == "psa"]

n1 = len(ad)
n2 = len(psa)

x1 = ad["converted"].sum()
x2 = psa["converted"].sum()


p1 = x1 / n1
p2 = x2 / n2


p_pool = (x1 + x2) / (n1 + n2)

se = (p_pool * (1 - p_pool) * (1/n1 + 1/n2)) ** 0.5

z = (p1 - p2) / se

p_value = 2 * (1 - norm.cdf(abs(z)))

lift = ((p1 - p2) / p2) * 100

significant = "Yes" if p_value < 0.05 else "No"

results = pd.DataFrame({
    "Z Score": [round(z, 2)],
    "P Value": [p_value],
    "Relative Lift %": [round(lift, 2)],
    "Statistically Significant": [significant]
})




results.to_csv("AB_Test_Results.csv", index=False)

print(results)