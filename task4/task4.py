laptop_quantity = 10
laptop_purchase = 2000
laptop_sale = 3000

monitor_quantity = 20
monitor_purchase = 500
monitor_sale = 800

keyboard_quantity = 50
keyboard_purchase = 80
keyboard_sale = 150


revenue = 0
costs = 0
delivery_costs = 0
profit = 0
sebestoimost_prodannih = 0
successful_orders = 0
unsuccessful_orders = 0
avg_cost = 0




laptop_sold = 0
monitor_sold = 0
keyboard_sold = 0


while True:
    print(f"=== WAREHOUSE MANAGEMENT ===\n"
      f"1. Show inventory\n"
      f"2. Receive goods\n"
      f"3. Create order\n"
      f"4. Financial report\n"
      f"5. Low stock report\n"
      f"0. Exit\n")

    operation = int(input("Select operation: \n"))


    match operation:
        case 0:
            break
        case 1:
            print(f"=== INVENTORY ===\n"
                  f"Laptop - quantity: {laptop_quantity}\n"
                  f"Monitor - quantity: {monitor_quantity}\n"
                  f"Keyboard - quantity: {keyboard_quantity}\n")
        case 2:
            print(f"Choose a good:\n"
                  f"1. Laptop\n"
                  f"2. Monitor\n"
                  f"3. Keyboard\n")
            while True:
                choice = int(input())
                if choice <= 0 or choice > 3:
                    print("Invalid choice. Please select a valid option.")
                    continue
                break
            
            while True:
                quantity = int(input("Enter the quantity: "))
                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    continue
                break
            if 0 < (laptop_quantity + keyboard_quantity + monitor_quantity) + quantity <= 100:
                match choice:
                    case 1:
                        laptop_quantity += quantity
                        costs += (quantity * laptop_purchase)
                    case 2:
                        monitor_quantity += quantity
                        costs += (quantity * monitor_purchase)
                    case 3:
                        keyboard_quantity += quantity
                        costs += (quantity * keyboard_purchase)
            else:
                print("Error: too much goods.")
        case 3:
            laptop_order = int(input("Enter the quantity of laptops to buy: "))
            if laptop_order < 0:
                print("Quantity must be greater than or equal to 0.")
                unsuccessful_orders += 1
                continue

            monitor_order = int(input("Enter the quantity of monitors to buy: "))
            if monitor_order < 0:
                print("Quantity must be greater than or equal to 0.")
                unsuccessful_orders += 1
                continue
                
            keyboard_order = int(input("Enter the quantity of keyboards to buy: "))
            if keyboard_order < 0:
                print("Quantity must be greater than or equal to 0.")
                unsuccessful_orders += 1
                continue
            
            if (laptop_order == 0) and (monitor_order == 0) and (keyboard_order == 0):
                print("Order must contain at least 1 item.")
                unsuccessful_orders += 1
            elif (laptop_quantity < laptop_order) or (monitor_quantity < monitor_order) or (keyboard_quantity < keyboard_order):
                print("Not enough items on the warehouse.")
                unsuccessful_orders += 1
            else:
                client_type = int(input("Enter the client type(1-basic,2-vip): "))
                if client_type != 1 and client_type != 2:
                    print("Invalid client type.")
                    unsuccessful_orders += 1
                else:
                    delivery_type = int(input("Enter the delivery type(1-standard,2-express): "))
                    if delivery_type != 1 and delivery_type != 2:
                        print("Invalid delivery type.")
                        unsuccessful_orders += 1
                    else:
                        discount = 0
                        delivery = 0
                        sebestoimost = 0
                        delivery_cost_for_shop = 0
                        
                        subtotal = (laptop_order * laptop_sale) + (monitor_order * monitor_sale) + (keyboard_order * keyboard_sale)
                        
                        if 1000 <= subtotal <= 2999.99:
                            discount = 0.05
                        elif 3000 <= subtotal <= 4999.99:
                            discount = 0.1
                        elif subtotal >= 5000:
                            discount = 0.15
                        
                        if client_type == 2:
                            discount += 0.05
                        
                        discount_amount = subtotal * discount
                        subtotal_after_discount = subtotal - discount_amount
                        
                        if delivery_type == 1:
                            delivery_costs += 25
                            delivery_cost_for_shop = 25
                            if subtotal_after_discount < 2000:
                                delivery = 25
                        elif delivery_type == 2:
                            delivery_cost_for_shop = 60
                            delivery_costs += 60
                            delivery = 60
                            
                        total = subtotal_after_discount + delivery 
                        sebestoimost += (laptop_order * laptop_purchase) + (monitor_order * monitor_purchase) + (keyboard_order * keyboard_purchase)
                        
                        
                        sebestoimost_prodannih += sebestoimost
                        revenue += total
                        profit_per_order = total - sebestoimost - delivery_cost_for_shop
                        profit += profit_per_order
                        successful_orders += 1
                        laptop_sold += laptop_order
                        monitor_sold += monitor_order
                        keyboard_sold += keyboard_order
                        
                        laptop_quantity -= laptop_order
                        monitor_quantity -= monitor_order
                        keyboard_quantity -= keyboard_order
                        
                        
                        print(f"=== ORDER SUMMARY ===\n"
                              f"Laptop: {laptop_order} x {laptop_sale} = {laptop_order*laptop_sale} PLN\n"
                              f"Monitor: {monitor_order} x {monitor_sale} = {monitor_order*monitor_sale} PLN\n"
                              f"Keyboard: {keyboard_order} x {keyboard_sale} = {keyboard_order*keyboard_sale} PLN\n"
                              f"Subtotal: {subtotal} PLN\n"
                              f"Discount: {discount*100}%\n"
                              f"Discount amount: {discount_amount} PLN\n"
                              f"Delivery: {delivery} PLN\n"
                              f"Total: {total} PLN\n"
                              f"Cost of goods: {sebestoimost} PLN\n"
                              f"Delivery cost: {delivery_cost_for_shop} PLN\n"
                              f"Profit: {profit_per_order} PLN\n"
                              f"Order successfully completed.\n")
        case 4:
            if successful_orders > 0:
                avg_cost = revenue / successful_orders
            print(f"=== FINANCIAL REPORT ===\n"
                  f"Revenue: {revenue} PLN\n"
                  f"Costs of sold goods: {sebestoimost_prodannih} PLN\n"
                  f"Delivery costs: {delivery_costs} PLN\n"
                  f"Profit: {profit} PLN\n"
                  f"Costs for new goods: {costs} PLN\n"
                  f"Successful orders: {successful_orders}\n"
                  f"Unsuccessful orders: {unsuccessful_orders}\n"
                  f"Average cost of order: {avg_cost} PLN\n"
                  f"Laptops sold: {laptop_sold}\n"
                  f"Monitors sold: {monitor_sold}\n"
                  f"Keyboards sold: {keyboard_sold}\n")
        case 5:
            if laptop_quantity >= 5:
                laptop_stock = "IN STOCK"
            elif 1 <= laptop_quantity < 5:
                laptop_stock = "LOW STOCK"
            else:
                laptop_stock = "OUT OF STOCK"
                
            if monitor_quantity >= 5:
                monitor_stock = "IN STOCK"
            elif 1 <= monitor_quantity < 5:
                monitor_stock = "LOW STOCK"
            else:
                monitor_stock = "OUT OF STOCK"
                
            if keyboard_quantity >= 5:
                keyboard_stock = "IN STOCK"
            elif 1 <= keyboard_quantity < 5:
                keyboard_stock = "LOW STOCK"
            else:
                keyboard_stock = "OUT OF STOCK"
            
            print(f"=== LOW STOCK REPORT ===\n"
                  f"Laptop: {laptop_stock}\n"
                  f"Monitor: {monitor_stock}\n"
                  f"Keyboard: {keyboard_stock}\n")