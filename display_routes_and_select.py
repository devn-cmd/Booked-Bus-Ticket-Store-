
route = {
        'Kochi to Trivandrum': {'time': '08:00 AM', 'price': 300},
        'Kozhikode to Kochi': {'time': '01:30 PM', 'price': 450},
        'Trivandrum to Palakkad': {'time': '10:00 AM', 'price': 550},
        'Kochi to Bangalore': {'time': '09:00 PM', 'price': 900},
    }

def display_routes():
    for i in route:
        print(f"{i}:=TIME:{route[i]['time']}, PRICE:{route[i]['price']}")

def select_route():
    place=input('select your route :')
    if place in route:
        return place
    else:
        print("entered route is not valid")
        return None
def display_time(place):
    time=route[place]['time']
    return  time
