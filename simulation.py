import random

#funcs
def trial(win_prob,balance,rounds):
    maxdrawdown = 0 
    peak = balance
    final_balance = balance
    
    for i in range(rounds):
        lose_prob = random.random()
        if lose_prob > win_prob:
            final_balance -= 1

        elif lose_prob < win_prob:
            final_balance +=1

        if final_balance > peak:
            peak = final_balance

        if final_balance < peak:
            drawdown = peak - final_balance
            if drawdown > maxdrawdown:
                maxdrawdown = drawdown

    return final_balance, maxdrawdown
    
    

def simulate(rounds,winprob,balance):
    above_start = 0
   
    final_balance,maxdrawdown = trial(winprob,balance,rounds)

    if final_balance > balance:
        above_start +=1
    print("The final balance was ",final_balance)
    print("The worst drawdown was ",maxdrawdown)

#main sequence
rounds = int(input("How many rounds to simulate: "))
win_prob = int(input(" What hsould be the win probabaility (percentage): "))/100
balance_ = int(input("What should the starting balance be: "))
simulate(rounds,win_prob,balance_)

        

