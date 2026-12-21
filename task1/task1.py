PIN = 1234

balance = 5000
withdrawn_total = 0
deposited_total = 0
commission_total = 0
successful_withdrawals = 0
unsuccessful_withdrawals = 0
succesful_deposits = 0
unsuccessful_deposits = 0
session_withdrawal_limit = 2000


pin_attempts = 3
flag = True
while flag:                                     # функция авторизации
    attempt = int(input("Enter PIN: "))
    pin_attempts -= 1
        
    if attempt == PIN:
        flag = False
        print("Authorization successful!")
        continue
        
        
    if pin_attempts == 0:
        print("You have run out of attempts.")
        break

    if attempt != PIN:
        print(f"Invalid PIN! Attempts left: {pin_attempts}.")
    
else:
    while True:                                                 # логика банкомата
        print()
        print(f"*************************\n")
        print()
        print('''=== ATM SYSTEM ===
        1. Check balance
        2. Deposit money
        3. Withdraw money
        4. Session statistics
        0. Exit
        ''')

        operation = int(input('Select operation: '))
        print()
        print("->")
        match operation:
            case 0:
                break
            case 1: 
                print(f"Your balance: {balance}.")    
            case 2:
                deposit_amount = int(input("Enter amount: "))
                if deposit_amount > 0 and deposit_amount % 10 == 0 and deposit_amount <= 5000:
                    balance += deposit_amount
                    deposited_total += deposit_amount
                    succesful_deposits += 1
                    print(f"Deposit successful. Balance: {balance} PLN.")
                else:
                    unsuccessful_deposits += 1
                    print("Invalid deposit amount.")
            case 3:
                withdrawal_amount = int(input("Enter amount: "))
                if withdrawal_amount > 0 and withdrawal_amount <= 1000 and withdrawal_amount % 10 == 0 and withdrawal_amount <= session_withdrawal_limit:
                    tmp_comission = 0.02 * withdrawal_amount
                    comission = tmp_comission if tmp_comission >= 5 else 5
                    full_withdrawal = withdrawal_amount + comission
                    if full_withdrawal < balance:
                        balance -= full_withdrawal
                        withdrawn_total += full_withdrawal
                        session_withdrawal_limit -= withdrawal_amount
                        successful_withdrawals += 1
                        commission_total += comission
                        print(f"Withdrawal successful. Comission: {comission} PLN. Balance: {balance} PLN.")
                    else:
                        unsuccessful_withdrawals += 1
                        print("Not enough funds!")
                else:
                    unsuccessful_withdrawals += 1
                    print("Invalid withdrawal amount!")
            case 4:
                print(f"Your account statistics:\n"
                    f"Successful deposits: {succesful_deposits}.\n"
                    f"Unsuccessful deposits: {unsuccessful_deposits}.\n"
                    f"Total deposits: {deposited_total}.\n"
                    f"----------\n"
                    f"Successful withdrawals: {successful_withdrawals}.\n"
                    f"Unsuccessful withdrawals: {unsuccessful_withdrawals}.\n"
                    f"Total withdrawals: {withdrawn_total}.\n"
                    f"----------\n"
                    f"Total comission: {commission_total}.\n"
                    f"----------\n"
                    f"Balance: {balance}.\n"
                    f"Account withdrawal limit: {session_withdrawal_limit}.\n"
                    )
            case _:
                print("Invalid operation!")