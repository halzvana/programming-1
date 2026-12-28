#challenge 3


def customer_discount(subtotal:float, customer:str) -> float: #calculating based on customer type
    if customer == 'staff' :
           subtotal = subtotal - subtotal * 0.25
    elif customer == 'student' :
            subtotal = subtotal - subtotal * 0.10
    elif customer == 'regular' :
            subtotal
    
    return subtotal

def happy_hour_discount(amount:float, hour:int) -> float: #calculating if its happy hour
    
    if  17 >= hour >= 15:
        amount = amount - amount * 0.15
    else:
        amount = amount
    
    return amount


def big_spender_bonus(amount:float) -> float: #calculating if total is more than 20 euros
    
    if amount >= 20 :
        amount = amount - 2
    else: 
        amount = amount
    return amount



def add_vat(net): #adding VAT to the total
    net = net + net * 0.19
    return net




def main():
    
    customer = str(input("What type of customer are you?(Regular, Staff, Student)"))
    customer = customer.lower()
    subtotal = float(input("What's your total?")) 
    hour = int(input("What time it is?"))
    
    if customer not in ('staff' ,'student' , 'regular') :
        print("Invalid")
    
    print(final_price(subtotal, customer, hour))
    
    

def final_price(subtotal: float, customer: str, hour: int) -> float :
    
    subtotal = customer_discount(subtotal, customer)
    subtotal = happy_hour_discount(subtotal, hour)
    subtotal = big_spender_bonus(subtotal)
    subtotal = add_vat(subtotal)
    subtotal = round(subtotal, 2) 
    subtotal = max(0, subtotal)
    return subtotal
    
main()




    

