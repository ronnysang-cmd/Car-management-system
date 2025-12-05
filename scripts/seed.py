from models import Session
from models.dealer import Dealer
from models.car import Car

s = Session()

# add test data
dealer = Dealer(name='Test Dealer', location='City')
s.add(dealer)
s.commit()

car1 = Car(make='Toyota', model='Camry', year=2020, price=20000, dealer_id=dealer.id)
car2 = Car(make='Honda', model='Civic', year=2019, price=18000, dealer_id=dealer.id)
s.add(car1)
s.add(car2)
s.commit()
s.close()

print('done')
