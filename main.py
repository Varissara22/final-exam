class Person:
    def __init__(self, name):
        self.name = name
    
    def introduce(self):
        print(f"Hi, I'm {self.name}.")

class Customer(Person):
    def __init__(self, name, address):
        super().__init__(name)
        self.address = address

    def place_order(self, item):
        itemplace = DeliveryOrder(self.name, item)
        return itemplace
        
class Driver(Person):
    def __init__(self, name, vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self, item, customer_name):
        print(f"{self.name} is delivering {item} to {customer_name} using {self.vehicle}.")

class DeliveryOrder:
    def __init__(self, customer, item, status='preparing'):
        self.customer = customer
        self.item = item
        self.status = status

    def assign_driver(self, driver):
        driver.deliver(self.item, self.customer)
        self.status = 'delivered'

    def summary(self, drivername):
        print('Order Summary:')
        print(f"Item: {self.item}")
        print(f"Customer: {self.customer}")
        print(f"Status: {self.status}")
        print(f"Driver: {drivername}")
        print()

def test_system():
    alice = Person('Alice')
    bob = Person('Bob')
    david = Person('David')

    alice.introduce()
    bob.introduce()
    david.introduce()
    print()
    alicus = Customer('Alice', 'Bangkok')
    bobcus = Customer('Bob', 'Nonthaburi')
    davidri = Driver('David', 'motorcycle')

    aliorder = alicus.place_order('Labtop')
    aliorder.summary(davidri.name)

    boborder = bobcus.place_order('Headphones')
    boborder.summary(davidri.name)

    aliorder.assign_driver(davidri)
    boborder.assign_driver(davidri)
    print()

    print('Final Status:')
    print(f"Order for {aliorder.item} → {aliorder.status}")
    print(f"Order for {boborder.item} → {boborder.status}")

if __name__ == "__main__" :
    test_system()