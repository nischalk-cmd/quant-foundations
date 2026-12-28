import csv
import matplotlib.pyplot as plt
import math
from datetime import datetime
dates = []
prices = []

with open("clean_prices.csv","r",encoding="utf-8") as f:
    
    reader = csv.DictReader(f)

    for index,row in enumerate(reader):
        price = float(row["close"])
        if math.isfinite(price) == True:
            prices.append(price)
        else:
            print(" IsFinite error on ",index)
            raise SystemExit

        dt = datetime.strptime(row["date"].strip(), "%Y-%m-%d")
        dates.append(dt)


if not dates:
    print("ERROR - Dates cannot be empty")
    raise SystemExit

if len(dates) != len(prices):
    print("ERROR - Length mismatch")
    raise SystemExit
fig, ax = plt.subplots()
ax.plot(dates,prices, marker = "o")

ax.set_title("Cleaned Closed Prices")
ax.set_xlabel("Date")
ax.set_ylabel("Close Price")

fig.autofmt_xdate()
fig.savefig("prices.png", dpi=150, bbox_inches="tight")
plt.show()




        
