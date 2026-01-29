'''
Docstring for Function.project_define
HINT : Conditional , Looping , List , Dictionary ,Function 

PROJECT name : CAR RENTAL APP

        REGISTRATION 
        LOGIN 

        1) Car owner 

        -> car name (suzuki,desire,kia,seltos)
        -> car type (auto,manual)
        ->price
        ->city

    - can check all requests for car rental 


        2) Customer 

            ->can register 
            
            -> can vie all cars 
            can view only city wise
            -> can view price wise


'''
"""
PROJECT NAME : CAR RENTAL APP
Concepts : Conditional, Looping, List, Dictionary, Functions
"""

owners = {}
customers = {}
cars = []
rental_requests = []


def owner_register():
    u = input("Owner username: ")
    p = input("Password: ")
    owners[u] = p
    print("Owner registered successfully")

def owner_login():
    u = input("Owner username: ")
    p = input("Password: ")
    if owners.get(u) == p:
        owner_menu(u)
    else:
        print("Invalid login")

def owner_menu(owner):
    while True:
        print("\n1) Add Car\n2) View Requests\n3) Logout")
        ch = input("Choice: ")

        if ch == "1":
            add_car(owner)
        elif ch == "2":
            view_requests(owner)
        elif ch == "3":
            break

def add_car(owner):
    car = {
        "owner": owner,
        "name": input("Car Name: "),
        "type": input("Type (Auto/Manual): "),
        "price": int(input("Price: ")),
        "city": input("City: ")
    }
    cars.append(car)
    print("Car added")

def view_requests(owner):
    found = False
    for req in rental_requests:
        if req["owner"] == owner:
            print(req)
            found = True
    if not found:
        print("No requests")


def customer_register():
    u = input("Customer username: ")
    p = input("Password: ")
    customers[u] = p
    print("Customer registered")

def customer_login():
    u = input("Customer username: ")
    p = input("Password: ")
    if customers.get(u) == p:
        customer_menu(u)
    else:
        print("Invalid login")

def customer_menu(customer):
    while True:
        print("\n1) View Cars\n2) City Wise\n3) Price Wise\n4) Rent Car\n5) Logout")
        ch = input("Choice: ")

        if ch == "1":
            view_all_cars()
        elif ch == "2":
            city_wise()
        elif ch == "3":
            price_wise()
        elif ch == "4":
            rent_car(customer)
        elif ch == "5":
            break

def view_all_cars():
    print("\nAvailable Cars:")
    for i in range(len(cars)):
        print(i, cars[i])

def city_wise():
    city = input("Enter city: ")
    for car in cars:
        if car["city"].lower() == city.lower():
            print(car)

def price_wise():
    price = int(input("Max price: "))
    for car in cars:
        if car["price"] <= price:
            print(car)

def rent_car(customer):
    view_all_cars()
    idx = int(input("Enter car index: "))

    car = cars[idx]
    request = {
        "customer": customer,
        "owner": car["owner"],
        "car": car["name"],
        "city": car["city"],
        "price": car["price"]
    }
    rental_requests.append(request)
    print("Request sent")


status = True

while status:
    print("\n--- CAR RENTAL APP ---")
    print("1) Car Owner\n2) Customer\n3) Exit")
    ch = input("Choice: ")

    if ch == "1":
        print("1) Register\n2) Login")
        x = input("Choice: ")
        if x == "1":
            owner_register()
        elif x == "2":
            owner_login()

    elif ch == "2":
        print("1) Register\n2) Login")
        x = input("Choice: ")
        if x == "1":
            customer_register()
        elif x == "2":
            customer_login()

    elif ch == "3":
        print("Exit")
        break
