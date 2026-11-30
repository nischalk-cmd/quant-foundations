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

        if avg3 <= avg5:
            chance_for_bull = True

        if avg3 > avg5 and chance_for_bull == True:
            print("It is a bullish crossover")
            chance_for_bull = False

        if avg3 < avg5 and chance_for_bull == False:
            print("It is a bearish crossover") 

    prev_ema = prices[i]*0.5 + 0.5* prev_ema   


