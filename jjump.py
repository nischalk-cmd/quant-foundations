import math
from datetime import datetime
import csv

with open("prices.csv","r",encoding="utf-8") as f:
    dates_seen = set()
    cleanrows = []

    reader = csv.DictReader(f)

    for index,row in enumerate(reader):

        try:
            price = float(row["close"])
            if math.isfinite(price) == False or price <= 0:
                continue
            
        except ValueError:
            print("Value error for price on ",index)
            continue

        try:
           
            date = row["date"].strip()
            date =  datetime.strptime(date, "%Y-%m-%d").date()
            

        except ValueError:
            print(" Date error on index ",index)
            continue

        if date in dates_seen:
            print("ERROR -Duplicate date on index ",index)
            continue

        
        
        dates_seen.add(date)
        tup = price,date
        cleanrows.append(tup)

    jumps = []
    gap_days = []
    peak = 0
    peak_day = None
    worst_drawdown = 0
    lowest,trough_date = cleanrows[0]
    worst_day =None
    recovery_dates = []
    drop_dates = []
    deviations = []
    

    

    for i in range(1,len(cleanrows)):
        prev_price,prev_date = cleanrows[i-1]
        curr_price,curr_date = cleanrows[i]

        gap = (curr_date-prev_date).days

        if i == 1:
            if prev_price > peak:
                peak = prev_price
                peak_day = prev_date
            if prev_price < lowest:
                lowest = prev_price
                trough_date = prev_date
            
        

        if curr_price > peak:
            peak = curr_price
            peak_day = curr_date

        elif curr_price == peak:
            recovery_dates.append(curr_date)

        if curr_price < lowest:
            lowest = curr_price
            trough_date = curr_date

        elif curr_price == lowest:
            drop_dates.append(curr_date)

            

        drawdown = ((peak - curr_price)/peak) * 100

        if drawdown > worst_drawdown:
            worst_drawdown = drawdown
            worst_day = curr_date

        if gap > 3:
            gap_data = gap,curr_date
            gap_days.append(gap_data)
            
        else:
            jump = math.log(curr_price/prev_price)
            jumps.append(jump)

    mean_jump = sum(jumps)/len(jumps)

    for i in range(len(jumps)):
        deviation = jumps[i] - mean_jump
        deviation = deviation ** 2
        deviations.append(deviation)

    ss =sum(deviations)
    variance = ss/(len(jumps)-1)
    daily_volat = math.sqrt(variance)
    annualised_vol = daily_volat * math.sqrt(252)



    for i in range(len(gap_days)):
        gap_len,end_date = gap_days[i]
        print(" Gap of ",gap_len," days ending on ",end_date)


    print(" Peak of ",peak, "on ",peak_day)
    for i in range(len(recovery_dates)):
        print("Recoveries of peak on ",recovery_dates[i])

    print("Lowest of ",lowest," on ", trough_date)
    for i in range(len(drop_dates)):
        print(" Drops on ",drop_dates[i])

    print("Worts drawdown of -", round(worst_drawdown,2), " %"," on ",worst_day)

    print("The variance is ",round(variance,5))
    print("The daily volatility is ", round(daily_volat,2))
    print("The annual volatility is ", round(annualised_vol,2))
        





        


        
        



        
        
            
    