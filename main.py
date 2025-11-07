# Let's create a function total_calc() 
# that helps us calculate and print out the total amount paid at a restaurant. 
# Given a bill amount and the percentage of the bill amount you decide to pay us a tip 
# (tip_perc ), this function calculates the total amount you should pay.


def total_calc(amount, tip_perc):
    total = amount + ((tip_perc/100)*amount)
    return total

amount = int(input("Enter the bill amount: "))
tip_perc = int(input("Enter the tip percentages: "))
print(total_calc(amount, tip_perc))
