#1

age =0

try:
    if age<5 and age>=0:
        print(' your ticket is Free')
    elif age<=12 and age>=5:
        print('your ticket costs $8')
    elif age <=64 and age >12:
        print('your ticket costs $15')
    elif age>=65:
        print("your ticket costs $10")
    if age<0:
        raise ValueError("invalid age")            
except ValueError as e:
    print(e)    
    
    

#2
cart_total =40
is_vip=False
promo_code='promo123'    
is_guest_user=True


if cart_total>=50 or is_vip:
    shipping_cost='free shipping'
else:
    shipping_cost='paid shipping'    
if not is_guest_user and promo_code!='':
    discount_type='10% discount'
else:
    discount_type='no discount'    

print(shipping_cost,' and ',discount_type)    

#3

correct_pin=1234
balance=1000.0


pin=int(input('please input your pin '))
requested_amount=float(input('how much would you like to withdraw? '))



try:
    if pin!=correct_pin:
        print('Incorrect PIN. Access Denied')
    else:
        if balance-requested_amount<0:
            print('Not enough balance')
        else:
            if requested_amount<0:
                raise ValueError("Invalid Amount")
            print(balance-requested_amount)        
    
except ValueError as e:
    print(e)    




