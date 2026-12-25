
import csv
from datetime import datetime

with open("prices.csv","r",encoding = "utf-8") as f:
    reader = csv.DictReader(f)
    header = reader.fieldnames
    with open ("clean_prices.csv","w",encoding="utf-8",newline="") as out_f:

        writer = csv.writer(out_f)
        writer.writerow(header)
        cleandata = []
        dates_seen = []

        for index,row in enumerate(reader):

            try:
                date_str = row["date"].strip()
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                print("Date error on idex ", index)
                continue



            try:
                price = float(row["close"])
                if price <= 0:
                    print("ERROR")
                    continue
            except ValueError:
                print(" Error on index: ",index)
                continue

            if date_str not in dates_seen:
                                    dates_seen.append(date_str)
            else:
                continue



            row["close"] = price   
            tup = (date_str,price)
            cleandata.append(tup)


        cleandata.sort()
        for i in range(len(cleandata)):
            writer.writerow(cleandata[i])
            



   

       


