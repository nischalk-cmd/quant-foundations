import random

ceiling_hit = 0
floor_hit =  0
rounds = []


#funcs

def run_simulation(win_prob,balance):
    global floor_hit, ceiling_hit
    floor = 0.5*balance
    ceiling = balance*2
    _rounds = 10000
    round = 0
    while floor< balance < ceiling and round < _rounds:
        prob = random.randint(0,100)
        if prob < win_prob:
            balance = balance *1.1
        else:
            balance = balance * 0.9
        round += 1
    final_balance = balance 
    if final_balance < floor:
        floor_hit += 1
    else:
        ceiling_hit += 1
    rounds.append(round)

def data(win_prob,balance,num_sim):
    for i in range ( 0,num_sim):
        run_simulation(win_prob,balance)

    risk_of_ruin = (floor_hit/num_sim)*100
    print(" Risk of ruin is ",risk_of_ruin)
    avg_round = sum(rounds)/len(rounds)
    print("The average number of rounds it took was ",round(avg_round,2))
    
    percent_win = round(ceiling_hit/num_sim,2) * 100
    
    print("Percent of times ceiling was hit is ",percent_win)
    


balance = int(input("How much money to begin with?"))
win_prob = int(input(" What should be the win rate?"))
simulate = int(input("How many times should we simulate?"))

data(win_prob,balance,simulate)






    
