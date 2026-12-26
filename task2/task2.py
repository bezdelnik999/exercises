while True:
    quantity = int(input("Enter the amount of employees: "))
    if quantity <= 0:
        print("Quantity of employees must be greater than 0. Try again.")
        continue
    break

name = None  # непустая строка
hourly_rate = 0 # больше 0
work_hours = 0 # 0-300
experience = 0 # 0-50
efficiency = 0 # 1-5, целое
being_late = 0 # 0-31, целое

salary = 0
regular_pay = 0
tmp_hours = 0
overtime_money = 0
experience_money = 0
efficiency_money = 0
insurance = 0
tax = 0
net = 0
gross = 0

total_gross = 0
full_net_salary = 0
full_tax = 0
full_insurance = 0

avg_net = 0
min_salary = 0
min_salary_employee = ''
max_salary = 0
max_salary_employee = ''

quantity_with_overtime = 0
quantity_without_bonus = 0

# берем первые 160 часов умножаем на ставку * 1
# дальше 20 * ставка * 1.5
# часы - 160 - 20 * ставка * 2
# все суммируем 

# сумма + (сумма * надбавка)
# если часов опоздания меньше 3 и эфф-ность больше 2 то сумма + (сумма * премию)
# считаем налог по частям
# страховка вся зарплата(до налогов) - 7%
#

for i in range(quantity):
    while True:
        name = input("Enter the name of the employee: ")
        if name == '':
            print("The name must not be empty. Try again.")
            continue
        break
    while True:
        hourly_rate = float(input("Enter the hourly rate of the employee: "))
        if hourly_rate <= 0:
            print("Hourly rate must be greater than 0. Try again.")
            continue
        break
    while True:
        work_hours = int(input("Enter the amount of work hours: "))
        if work_hours < 0 or work_hours > 300:
            print("The amount of work hours must be in the range between 0 - 300. Try again.")
            continue
        break
    
    if work_hours <= 160:
        salary = work_hours * hourly_rate
        overtime_money = 0
        regular_pay = salary
    if 160 < work_hours <= 180:
        tmp_hours = work_hours - 160
        overtime_money = (tmp_hours * 1.5 * hourly_rate)
        regular_pay = (160 * hourly_rate)
        salary = regular_pay + overtime_money
        
    if work_hours > 180:
        tmp_hours = work_hours - 180
        overtime_money = (20 * 1.5 * hourly_rate) + (tmp_hours * 2 * hourly_rate)
        regular_pay = (160 * hourly_rate)
        salary = regular_pay + overtime_money
    
    while True:
        experience = int(input("Enter years of experience: "))
        if experience < 0 or experience > 50:
            print("The amount of years must be in the range between 0 - 50. Try again.")
            continue
        break
    while True:
        efficiency = int(input("Enter the efficiency of employee: "))
        if efficiency < 1 or efficiency > 5:
            print("The efficiency rate must be in the range between 1 - 5. Try again.")
            continue
        break
    while True:
        being_late = int(input("Enter the amount of days the employee was late: "))
        if being_late < 0 or being_late > 31:
            print("The amount of days must be in the range between 0 - 31. Try again.")
            continue
        break
    
    if experience <= 1:
        experience_money = 0
    if 2 <= experience <= 4:
        experience_money = salary * 0.05
    if 5 <= experience <= 9:
        experience_money = salary * 0.1
    if experience >= 10:
        experience_money = salary * 0.15
    
    if being_late < 3:
        if efficiency < 3:
            efficiency_money = 0
        if efficiency == 3:
            efficiency_money = salary * 0.05
        if efficiency == 4:
            efficiency_money = salary * 0.1
        if efficiency == 5:
            efficiency_money = salary * 0.2
    else:
        efficiency_money = 0
    
    gross = salary + experience_money + efficiency_money
    
    total_gross += gross
    
    insurance = gross * 0.07
    
    if gross <= 3000:
        tax = 0
    if 3000 < gross <= 8000:
        tax = (gross - 3000) * 0.12
    if gross > 8000:
        tax = (5000 * 0.12) + (gross - 8000) * 0.25
    
    net = gross - tax - insurance
    
    full_tax += tax
    full_insurance += insurance
    full_net_salary += net
    
    if i == 0:
        min_salary = net
        max_salary = net
        min_salary_employee = name
        max_salary_employee = name
        
    
    if net < min_salary:
        min_salary = net
        min_salary_employee = name
    if net > max_salary:
        max_salary = net
        max_salary_employee = name
            
    if work_hours > 160:
        quantity_with_overtime += 1
        
    if efficiency >= 3 and being_late >= 3:
        quantity_without_bonus += 1

    print()
    print(f"=== EMPLOYEE PAYSLIP ===\n"
          f"Employee: {name}\n"
          f"Regular pay: {regular_pay:.2f} PLN\n"
          f"Overtime pay: {overtime_money:.2f} PLN\n"
          f"Experience bonus: {experience_money:.2f} PLN\n"
          f"Performance bonus: {efficiency_money:.2f} PLN\n"
          f"Gross salary: {gross:.2f} PLN\n"
          f"Income tax: {tax:.2f} PLN\n"
          f"Insurance: {insurance:.2f} PLN\n"
          f"Net salary: {net:.2f} PLN\n")

avg_net = full_net_salary / quantity

print(f"=== COMPANY REPORT ===\n"
      f"Quantity of employees: {quantity}\n"
      f"Total gross: {total_gross:.2f} PLN\n"
      f"Total net: {full_net_salary:.2f} PLN\n"
      f"Total tax: {full_tax:.2f} PLN\n"
      f"Total insurance: {full_insurance:.2f} PLN\n"
      f"====================\n"
      f"Average net: {avg_net:.2f} PLN\n"
      f"Maximal net: {max_salary:.2f} PLN\n"
      f"Minimal net: {min_salary:.2f} PLN\n"
      f"====================\n"
      f"Name of employee with the biggest net: {max_salary_employee}\n"
      f"Name of employee with the least net: {min_salary_employee}\n"
      f"====================\n"
      f"Quantity of employees with overtime: {quantity_with_overtime}\n"
      f"Quantity of employees without bonus: {quantity_without_bonus}\n")