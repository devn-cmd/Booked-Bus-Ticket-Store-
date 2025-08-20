def calc_discount(price, number_of_seat, category,age):
    age=int(age)
    if category == 'Student':
        discount = ((number_of_seat * price) / 100)*15
    elif category == 'Senior' and age>60:
        discount = ((number_of_seat * price) / 100)*20
    else:
        discount = 0
    return discount
