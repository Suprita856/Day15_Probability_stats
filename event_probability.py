P_heads = 1/2
P_six = 1/6

P_independent = P_heads * P_six

print("Independent Event Probability (Heads AND 6): {:.4f}".format(P_independent))

P_first_red = 5/10
P_second_red_given_first = 4/9

P_dependent = P_first_red * P_second_red_given_first

print("Dependent Event Probability (Two Reds without replacement): {:.4f}".format(P_dependent))




#output
C:/Users/GIT/Desktop/suprita/Day15_Probability_stats/event_probability.py
Independent Event Probability (Heads AND 6): 0.0833
Dependent Event Probability (Two Reds without replacement): 0.2222
