loan_amount = 0
annual_interest_rate = 0
monthly_payment = 0
extra_monthly_payment = 0
interest_rate_change_month = 0
new_annual_interest_rate = 0


interest = 0
total_regular_payments = 0
total_extra_payments = 0
total_interest_accrued = 0
total_amount_paid = 0
maximum_monthly_interest = 0
months_simulated = 0
warning_shown = False


while True:
    loan_amount = float(input("Enter the loan amount: "))
    if loan_amount <= 0:
        print("Loan amount must be greater than 0. Try again.")
        continue
    break

while True:
    annual_interest_rate = float(input("Enter annual interest rate (%): "))
    if annual_interest_rate < 0: 
        print("Interest rate must be at least 0. Try again.")
        continue
    break

while True:
    monthly_payment = float(input("Enter monthly payment: "))
    if monthly_payment <= 0:
        print("The amount of payment must be greater than 0. Try again.")
        continue
    break

while True:
    extra_monthly_payment = float(input("Enter the amount of extra monthly payment: "))
    if extra_monthly_payment < 0:
        print("Extra monthly payment must be at least 0. Try again.")
        continue
    break

while True:
    interest_rate_change_month = int(input("Enter the interest rate change month: "))
    if interest_rate_change_month < 0:
        print("Number must be 0 if rate will not change or any positive integer. Try again.")
        continue
    break

if interest_rate_change_month != 0:
    while True:
        new_annual_interest_rate = float(input("Enter the new annual interest rate: "))
        if new_annual_interest_rate < 0:
            print("Interest rate must be at least 0. Try again.")
            continue
        break

balance = loan_amount

for month in range(1, 601):
    
    months_simulated += 1
    
    
    if month == interest_rate_change_month:
        annual_interest_rate = new_annual_interest_rate
    
    interest = balance * annual_interest_rate / (100 * 12)
    interest = round(interest, 2)
    
    if interest > (monthly_payment + extra_monthly_payment) and not warning_shown:
        print()
        print("Your monthly payment is less than monthly interest, so your debt will be increasing.\n")
        warning_shown = True
    
    if interest > maximum_monthly_interest:
        maximum_monthly_interest = interest
    
    total_interest_accrued += interest
    balance += interest
    if balance < monthly_payment:
        total_regular_payments += balance
        balance = 0
    else:    
        balance -= monthly_payment
        total_regular_payments += monthly_payment
        if balance < extra_monthly_payment:
            total_extra_payments += balance
            balance = 0
        else:
            balance -= extra_monthly_payment
            total_extra_payments += extra_monthly_payment
    
    total_regular_payments = round(total_regular_payments, 2)
    total_extra_payments = round(total_extra_payments, 2)
    total_interest_accrued = round(total_interest_accrued, 2)
    balance = round(balance, 2)
    
    if balance == 0 or month == 600:
        break

total_amount_paid += (total_regular_payments + total_extra_payments) 
total_amount_paid = round(total_amount_paid, 2)

print()
print(f"=== LOAN SUMMARY ===\n"
      f"Loan status: {'REPAID' if balance == 0 else 'NOT REPAID'}\n"
      f"Original loan amount: {loan_amount}\n"
      f"Months simulated: {months_simulated}\n"
      f"Total regular payments: {total_regular_payments}\n"
      f"Total extra payments: {total_extra_payments}\n"
      f"Total interest accrued: {total_interest_accrued}\n"
      f"Total amount paid: {total_amount_paid}\n"
      f"Remaining debt: {balance}\n"
      f"Maximum monthly interest: {maximum_monthly_interest}\n")