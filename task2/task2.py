quantity = int(input("Enter the amount of employees: "))

name = None  # непустая строка
hourly_rate = None # больше 0
work_hours = None # 0-300
experience = None # 0-50
efficiency = None # 1-5, целое
being_late = None # 0-31, целое



total_salary = 0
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

for i in range(quantity):                   # потом доделаю
    while True:
        name = input("Enter the name of the employee: ")
        if name == '':
            print("The name must not be empty. Try again.")
            continue
        break
    while True:
        hourly_rate = float(input("Enter the hourly rate of the employee: "))
        if hourly_rate < 0:
            print("Hourly rate must be at least 0 hours. Try again.")
            continue
        break
    while True:
        work_hours = int(input("Enter the amount of work hours: "))
        if work_hours < 0 or work_hours > 300:
            print("The amount of work hours must be in the range between 0 - 300. Try again.")
            continue
        break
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