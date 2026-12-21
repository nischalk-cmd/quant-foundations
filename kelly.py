import random
import statistics

def helper(win_prob,start_balance,rounds_cap,num_runs,fraction):
    if not (0.0 <=  win_prob <= 1.0):
        raise ValueError(" Win probabaility is out of range")
    elif start_balance <= 0:
        raise ValueError(" Starting baalnce cannot be 0 or negative")
    elif rounds_cap <= 0:
        raise ValueError(" Rounds cap cannot be 0 or less")
    elif num_runs <= 0:
        raise ValueError(" Number of runs cannot be 0 or less")
    
    if len(fraction) == 0:
        raise ValueError(" List cannot be empty")
    else:
        for x in range(0,len(fraction)):
            if not(0.0 <= fraction[x] <= 1.0):
                raise ValueError (f" Fraction inavlid on index{x}")


def simulate_path(win_prob,start_balance,rounds_cap,fraction,rng):
    rounds = 0
    current_balance = start_balance
    peak = start_balance
    max_drawdown = 0.0
    while current_balance >0 and rounds != rounds_cap:
        lose_prob = rng.random()

        if lose_prob < win_prob:
            current_balance *= (1 + fraction)
        else:
            current_balance *= (1 - fraction)
        if current_balance > peak:
            peak = current_balance
        if peak - current_balance > max_drawdown:
            max_drawdown = peak - current_balance
        rounds += 1

    return current_balance,max_drawdown

def main():
        rng = random.Random(23)
        fractions = []
        win_prob = float(input(" What is the probability u win in decimal: "))
        start_balance = float(input("What is the starting balance"))
        rounds_cap = int(input("What is the maximum number of rounds b4 the simulation stops : "))
        num_runs = int(input("How many rounds to run each fraction: "))
        for i in range(0,5):
            frac = float(input("Enter a farction which is at stake in decimal: "))
            fractions.append(frac)
        helper(win_prob,start_balance,rounds_cap,num_runs,fractions)


        summaries = []
        for i in range(0,len(fractions)):
            drawdown_list = []
            final_balance_list = []
            busts = 0
            for x in range(0,num_runs):
                final_balance, max_drawdown = simulate_path(win_prob,start_balance,rounds_cap,fractions[i],rng)
                drawdown_list.append(max_drawdown)
                final_balance_list.append(final_balance)
                if final_balance <= start_balance * 0.01:
                    busts +=1
            worst_single_drawdown = max(drawdown_list)
            avg_balance = sum(final_balance_list)/len(final_balance_list)
            rate_of_ruin = busts/num_runs
            median_balance = statistics.median(final_balance_list)
            
            summaries.append({"fraction": fractions[i], "ruin_rate": rate_of_ruin, "mean_balance": avg_balance, "median_balance": median_balance, "worst_drawdown": worst_single_drawdown})
        print(f"{'Frac':>6} {'Ruin%':>8} {'Mean':>10} {'Median':>10} {'WorstDD':>10}")
        for row in summaries:
            print(f"{row['fraction']:>6.2f} {row['ruin_rate']*100:>7.1f}% {row['mean_balance']:>10.2f} {row['median_balance']:>10.2f} {row['worst_drawdown']:>10.2f}")

        

            
        
main()
        
