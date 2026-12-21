PIN = 9999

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
    print('test')