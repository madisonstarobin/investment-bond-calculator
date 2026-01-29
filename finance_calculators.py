#This program allows the user to calculate investment growth or monthly bond repayments based on the user input
import math
#asking user if they want to select investment or bond
asset_type = input(''' 
      Investment - to calculate the amount of interest you'll earn on
      your investment.
      Bond - to calculate the amount you'll have to pay on a home 
      loan.

      Enter either "investment" or "bond" from the menu above to proceed: ''')
#Convert input to lowercase so the program accepts variations line 'Bond' and 'BOND'
asset_type = asset_type.lower()

#Investment
if asset_type == "investment":
    deposit_amount = input("Enter amount of money being deposited: ")
    #Convert user input into a clean integer by removing commas and currency symbols
    deposit_amount = deposit_amount.replace(",", "")
    deposit_amount = deposit_amount.strip('$')
    deposit_amount = int(deposit_amount)
    annual_interest_rate = input("Enter interest rate: ")
    #Convert interest input into a decimal for calculations
    annual_interest_rate = annual_interest_rate.strip('%')
    annual_interest_rate = float(annual_interest_rate)
    annual_interest_rate = annual_interest_rate/100
    investment_years = int(input("Enter number of years you are planning to invest: "))
    interest_type = input('''Choose between simple interest or compound interest by entering 
either "simple" or "compound": ''')
    interest_type = interest_type.lower()    
    #Apply the simple interest formula: A = P * (1 + r * t)
    if interest_type == "simple":
        total_amount = deposit_amount * (1 + annual_interest_rate*investment_years)
        total_amount = round(total_amount,2)
        total_amount = str(total_amount)
        print("The total amount once interest has been applied is: $" + total_amount)
    #Apply the compound interst formula: A = P * (1 + r)^t
    elif interest_type == "compound":
        total_amount = deposit_amount * math.pow((1 + annual_interest_rate), investment_years)
        total_amount = round(total_amount,2)
        total_amount = str(total_amount)
        print("The total amount once interest has been applied is: $" + total_amount)

elif asset_type == "bond":
    house_value = input("Enter the present value of the house: ")
    house_value = house_value.replace(",", "")
    house_value = house_value.strip('$')
    house_value = int(house_value)
    monthly_interest_rate = input("Enter interest rate: ")
    monthly_interest_rate = monthly_interest_rate.strip('%')
    monthly_interest_rate = float(monthly_interest_rate)
    monthly_interest_rate = monthly_interest_rate/100
    #Convert annual interest rate to monthly rate for the bond repayment formula
    monthly_interest_rate = monthly_interest_rate/12
    repayment_months = int(input("Enter number of months you are planning to take to repay the bond: "))
    #Apply the standard bond repayment formula to calculate the monthly payments
    monthly_payment = (monthly_interest_rate * house_value) / (1 - (1 + monthly_interest_rate) ** (-repayment_months))
    monthly_payment = round(monthly_payment,2)
    monthly_payment = str(monthly_payment)
    print("The amount of money you will have to repay each month is: $" + monthly_payment)

else:
    print("Invalid Entry.")