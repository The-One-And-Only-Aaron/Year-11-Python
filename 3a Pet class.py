p1 = Pet('Bonnie', 'Cat', 3, 'True', '3254 6879 5732 2169', '17 Park Drive, The Shire 369', 'Annie Jenkins', 0, 'Dog', 'Foxy', 'True')

print('name:', p1.name)
print('category:', p1.category)
print('age:', p1.age)
print('ccard:', p1.ccard)
print('Vaccinated:', p1.vaccinated)
print('address:', p1.address)
print('balance:', p1.balance)
print('other animal category:',p1.species)
print('other animal name:', p1.animalvaccinated)

name = 'Bonnie'
animal_category = 'Cat'
age = 3 #integer
vaccinated = True
ccard = '3254 6879 5732 2169'
billing_address = '17 Park Drive, The Shire 3695'
owner_name = 'Annie Jenkins'
account_balance = 0

class Car:
    def __init__(self, Model, Engine, Transmission, Tyres, Brakes, Suspensions, Battery, Alternator, Radiator, Exhaust, Fuel, Dashboard, Steering):
        self.model = Model
        self.engine = Engine
        self.transmission = Transmission
        self.tyres = Tyres
        self.brakes = Brakes
        self.suspensions = Suspensions
        self.battery = Battery
        self.alternator = Alternator
        self.radiator = Radiator
        self.exhaust = Exhaust
        self.fuel = Fuel
        self.dashboard = Dashboard
        self.steering = Steering

p2 = Car('Toyota camry 2008', '3.5-liter V6 engine (2GR-FE)', 'Automatic', '215/60 R16', 'Brake pads', 'Camery-Suspensions', '12V lead acid car battery', 'OEX Alternator 12V 80A Denso Style', 'ACV40 Automatic 4cyl 2.4L 2AZ-FE', 'Camry Exhaust', 'unleaded petrol', 'Camery Dashboard', 'Camery Steeringw wheel')

print('car model:', p2.model)
print('engine:', p2.engine)
print('transmission:', p2.transmission)
print('tyres:', p2.tyres)
print('brakes:', p2.brakes)
print('suspensions:', p2.suspensions)
print('battery:', p2.battery)
print('alternator:', p2.alternator)
print('radiator:', p2.radiator)
print('exhaust:', p2.exhaust)
print('fuel:', p2.fuel)
print('dashboard:', p2.dashboard)
print('steering:', p2.steering)

