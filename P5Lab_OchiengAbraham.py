#Abraha Ochieng
#date: 12/1/2025
#Using user-defined functions 

import random

def disperse_change(change): 
    
    #converting the value to an integer 
    change = round(change * 100)

    print(f"change owed as integer: {change}")

    #determine how may coins are needed
    num_dollars = change // 100 
    change = change - (num_dollars * 100)

    num_quarters = change // 25
    change = change - (num_quarters * 25)

    num_dimes = change // 10
    change = change - (num_dimes * 10)

    num_nickels = change // 5
    change = change - (num_nickels * 5)

    num_pennies = change 


    if num_dollars > 0:
        if num_dollars == 1:
            print(f"{num_dollars} dollar")
        else:
            print(f"{num_dollars} dollars")

    if num_quarters > 0:
        if num_quarters == 1:
            print(f"{num_quarters} quarter")
        else:
            print(f"{num_quarters} quarters")

    if num_dimes > 0:
        if num_dimes == 1:
            print(f"{num_dimes} dime")
        else:
            print(f"{num_dimes} dimes")

    if num_nickels > 0:
        if num_nickels == 1:
            print(f"{num_nickels} nickel")
        else:
            print(f"{num_nickels} nickels")

    if num_pennies > 0:
        if num_pennies == 1:
            print(f"{num_pennies} penny")
        else:
            print(f"{num_pennies} pennies")

def main():
    #logic goes here

    #Generate the amount owed
    amount_owed = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe: ${amount_owed:.2f}")

    #create variable to represent money inserted into machine
    money_inserted = float(input("Enter the amount of money you are inserting into the self-checkout: $"))

    #calculate the change owed
    change_owed = money_inserted - amount_owed
    print(f"change owed: ${change_owed:.2f}")

    #call the disperse_change function 
    disperse_change(change_owed)


#call the main function
main()
