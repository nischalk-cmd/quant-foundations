import math


#arrays and variables
listpercent = []

values = [130, 128, 122, 115, 118, 108, 112, 120, 105, 110]




#funcs

def PercentChange(price,priceb4):
    change = ((price-priceb4)/priceb4)*100
    listpercent.append(change)
    return change

def Classify(pricetdy,priceeearly):
    rounded = (round(PercentChange(pricetdy,priceeearly),2))

    if rounded > 0:
        print("It was a profit of ",rounded," %")
    elif rounded < 0:
        print("It was a loss of ",rounded," %")
    else:
        print("It was flat")


def volatiliy():
    variances = []
    mean = sum(listpercent)/len(listpercent)
    for i in range(len(listpercent)):
        differences = (listpercent[i] - mean)**2
        variances.append(differences)
    avg = sum(variances)/len(variances)
    volatile = round(math.sqrt(avg),3)
    print("The volatility is ",volatile)



# main sequence
for x in range(len(values)):
    print("Todays price was", values[x])
    if x > 0 :
        Classify(values[x],values[x-1])


max_gain = max(listpercent)
max_loss = min(listpercent)

print("The highets gain was ",max_gain)
print("The highest loss was ",max_loss)
volatiliy()














