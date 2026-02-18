P_spam = 0.1
P_ham = 0.9

P_free_given_spam = 0.9
P_free_given_ham = 0.05

P_free = P_free_given_spam * P_spam + P_free_given_ham * P_ham

P_spam_given_free = (P_free_given_spam * P_spam) / P_free

print("Probability the email is Spam given it contains 'Free': {:.4f}".format(P_spam_given_free))


#output
C:/Users/GIT/Desktop/suprita/Day15_Probability_stats/bayes_spam_filter.py
Probability the email is Spam given it contains 'Free': 0.6667
