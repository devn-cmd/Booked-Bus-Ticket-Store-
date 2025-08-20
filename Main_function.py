from display_routes_and_select import display_routes
from display_routes_and_select  import select_route,route
from display_routes_and_select  import display_time
from select_category import select_category
from calc_discount import calc_discount
def main():
    display_routes()
    print("#_#"*100)
    name = input("Enter your name: ")
    while True:
        phone = input("Enter your phone number: ")
        if phone.isdigit():
            if int(len(phone))==10:
                break
        else:
            print("entered phone number is invalid")
   #####################################################
    while True:
        age =(input("Enter your age: "))
        if age.isdigit():
            newage=int(age)
            if 0<newage<100:
                break
        else:
            print('enter your valid age')
##########################################################
    category = None
    while not category:
        category = select_category()
########################################################
    selected_route = None
    while not selected_route:
        selected_route =select_route()
    departtime=display_time(place=selected_route)
########################################################
    number_of_seat = int(input('Enter number of seats needed: '))
########################################################
    price = route[selected_route]['price']
    discount = calc_discount(price, number_of_seat, category,age)
    total = price * number_of_seat
########################################################
    print('--------------------------------')
    print("BUS TICKET - TRAVEL AGENCY")
    print('--------------------------------')
    print(f"Name: {name}")
    print(f"Phone: {phone}")
    print(f"Age: {age}")
    print(f"Route: {selected_route}")
    print(f"Departure Time: {departtime}")
    print(f"Category: {category}")
    print(f"Seats Booked: {number_of_seat}")
    print('--------------------------------')
    print(f"Ticket Price : ₹{price}")
    print(f"Total amount :₹{total}")
    print(f"Discount  :₹{discount}")
    print(f"Final Amount  :₹{total-discount}")
    print('--------------------------------')
    print()
    print(f"Thank you for booking with usHave a safe journey,{name}")
######################################################
    f = open('C:/Users/devad/PycharmProjects/devpov/MAIN project/ticket', 'a', encoding='utf-8')
    f.write('--------------------------------\n')
    f.write("BUS TICKET - TRAVEL AGENCY\n")
    f.write('--------------------------------\n')
    f.write(f"Name: {name}\n")
    f.write(f"Phone: {phone}\n")
    f.write(f"Age: {age}\n")
    f.write(f"Route: {selected_route}\n")
    f.write(f"Departure Time: {departtime}\n")
    f.write(f"Category:{category}\n")
    f.write(f"seat Booked: {number_of_seat}\n")
    f.write(f"Ticket Price : ₹{price}\n")
    f.write(f"Total amount : ₹{total}\n")
    f.write(f"Discount  : ₹{discount}\n")
    f.write(f"Final Amount  : ₹{total - discount}\n")
    f.write('--------------------------------\n')
main()