from models import Session, Base, engine
from models.car import Car
from models.dealer import Dealer
from models.sale import Sale

# create tables
Base.metadata.create_all(engine)

def menu():
    print("\n1. Add Dealer")
    print("2. Add Car")
    print("3. List Cars")
    print("4. Sell Car")
    print("5. Summary")
    print("6. Exit")

def add_dealer():
    name = input("Dealer name: ")
    location = input("Location: ")
    
    session = Session()
    dealer = Dealer(name=name, location=location)
    session.add(dealer)
    session.commit()
    session.close()
    print("added")

def add_car():
    session = Session()
    dealers = session.query(Dealer).all()
    
    if not dealers:
        print("no dealers")
        session.close()
        return
    
    for dealer in dealers:
        print(f"{dealer.id}. {dealer.name}")
    
    make = input("Make: ")
    model = input("Model: ")
    year = int(input("Year: "))
    price = float(input("Price: "))
    dealer_id = int(input("Dealer ID: "))
    
    car = Car(make=make, model=model, year=year, price=price, dealer_id=dealer_id)
    session.add(car)
    session.commit()
    session.close()
    print("added")

def list_cars():
    session = Session()
    cars = session.query(Car).all()
    
    if not cars:
        print("no cars")
        session.close()
        return
    
    for car in cars:
        print(f"{car.id}: {car.make} {car.model} {car.year} ${car.price}")
    
    session.close()

def sell_car():
    session = Session()
    cars = session.query(Car).all()
    
    if not cars:
        print("no cars")
        session.close()
        return
    
    list_cars()
    
    car_id = int(input("Car ID: "))
    customer = input("Customer: ")
    price = float(input("Price: "))
    
    sale = Sale(car_id=car_id, customer_name=customer, sale_price=price)
    session.add(sale)
    session.commit()
    session.close()
    print("sold")
def summary():
    session = Session()
    cars = session.query(Car).count()
    dealers = session.query(Dealer).count()
    sales = session.query(Sale).count()
    print(f"Cars: {cars}")
    print(f"Dealers: {dealers}")
    print(f"Sales: {sales}")
    session.close()


def main():
    while True:
        menu()
        choice = input("> ")
        if choice == "1":
            add_dealer()
        elif choice == "2":
            add_car()
        elif choice == "3":
            list_cars()
        elif choice == "4":
            sell_car()
        elif choice == "5":
            summary()
        elif choice == "6":
            break
        else:
            print("invalid")

if __name__ == "__main__":
    main()