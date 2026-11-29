#arrays

values = [100, 104, 110, 108, 102, 95, 98, 115, 112, 90, 94]
highest = 0
worst_drop = 0
peak_day = 0
lowest_day = 0

#func
def drawdown(price):
    drawdown_perc = ((price-highest)/highest)*100
    return drawdown_perc




for i in range (len(values)):
    if values[i] >= highest:
        highest = values[i]
        
        
    drawdown_var = drawdown(values[i])
    if drawdown_var < worst_drop:
        worst_drop = drawdown_var
        lowest_day = values[i]
        peak_day = highest  
        

print("The highest price was ",highest)
print("The worst drop was ",round(worst_drop,2))
print("The crash occurred after the price was ",peak_day," and it dropped to ",lowest_day)



