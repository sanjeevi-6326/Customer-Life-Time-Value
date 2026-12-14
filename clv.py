import sqlite3, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
MARGIN, YEARS = 0.20, 2   # assumptions, not measured
df = pd.read_sql("SELECT o.*, c.city FROM orders o JOIN customers c USING(customer_id)", sqlite3.connect("shop.db"), parse_dates=["order_date"])
df["first"] = df.groupby("customer_id").order_date.transform("min")
# customers who joined Jan-Jun, so each has a full 6-month window
w = df[(df["first"] < "2026-07-01") & (df.order_date < df["first"] + pd.DateOffset(months=6))]
def clv(g):
    n = g.customer_id.nunique(); aov = g.amount.mean(); freq = 2 * len(g) / n
    return pd.Series({"customers": n, "AOV": aov, "orders_per_year": freq, "CLV": aov * freq * YEARS * MARGIN})
overall = clv(w)
city = pd.DataFrame({c: clv(g) for c, g in w.groupby("city")}).T.sort_values("CLV", ascending=False)
sens = pd.DataFrame([[overall.AOV*overall.orders_per_year*y*m for m in (.15,.20,.25)] for y in (1,2,3)],
                    index=["1 year","2 years","3 years"], columns=["15% margin","20% margin","25% margin"])
print(overall.round(2)); print(city.round(2)); print(sens.round(0))
city.round(2).to_csv("clv_by_city.csv"); sens.round(0).to_csv("sensitivity.csv")
plt.figure(figsize=(9, 9)); b = plt.bar(city.index, city.CLV, color="#0ea5e9")
plt.bar_label(b, labels=[f"₹{v:,.0f}" for v in city.CLV], fontsize=13)
plt.title("Estimated 2-year CLV by city (20% margin, simulated data)", fontsize=14)
plt.ylabel("₹"); plt.tight_layout(); plt.savefig("clv_chart.png", dpi=120)
