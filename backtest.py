cash = 10000.0
shares = 0.0

prices = [100, 102, 101, 105, 108, 107, 103, 99, 97, 101, 106, 111]
prev_ema = float(prices[0])
chance_for_bull = False

def avg_3day(index):
    average = (prices[index] + prices[index-1] + prices[index-2])/3
    return float(average)

def avg_5day(index):
    avg = (prices[index]+prices[index-1]+prices[index-2]+prices[index-3]+prices[index-4])/5
    return float(avg)

for i in range (len(prices)):
    print("Todays price is ",prices[i])
    if i >=2:
        avg3 = round(avg_3day(i),2)
        print("The average for the last 3 days is ",avg3)
    if i>=4:
        avg5 = round(avg_5day(i),2)
        print("The average for the last 5 days is ",avg5)
        print("The EMA is ",(prev_ema))

        raw_avg3 = avg_3day(i),2
        raw_avg5 = avg_5day(i),2

        if raw_avg3 <= raw_avg5:
            chance_for_bull = True

        if raw_avg3 > raw_avg5 and chance_for_bull == True and cash>0:
            shares = cash/prices[i]
            cash = 0
            print("Bought ",shares," shares at ",prices[i])
            chance_for_bull = False

        if raw_avg3 < raw_avg5 and chance_for_bull == False and shares >0:
            cash = shares*prices[i]
            print("Sold ",shares," at ",prices[i])
            shares = 0
            
            chance_for_bull = True

    prev_ema = prices[i]*0.5 + 0.5* prev_ema   

print("Cash left is ", cash)
print("Shares left are ",shares)

final_value = cash + (shares*prices[-1])

if final_value > 10000:
    print("profit of ",final_value - 10000)

elif final_value < 10000:
    print("Loss of ", 10000-final_value)

else:
    print("No gain or loss")