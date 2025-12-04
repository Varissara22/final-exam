# Delivery

This is a basic Python project that demonstrates object-oriented programming (OOP) in Delivery app which is have a customer, driver and status to show the process. 

---

## Features

This work has 4 classes: Person class, Customer class, Driver class and DeliverOrder class.

The `Person` class supports the following operations:

* **Create Person blueprint:** It is used as the mother class (Inherence atrribute 'name') for Customer class and Driver class.
* **introduce:** Print greeting message to the user with "Hi, I'm {name}."

The `Customer` class supports the following operations:

* **Create Customer:** It is child class from class Person which using the attribute name. But Addition their own attribute which is address.
* **place_order:** In this method, we need an additionl attribute which is item for making an order object. After all return the order which is object.

The `Driver` class supports the following operations:

* **Create Driver:** It is child class from class Person which using the attribute name same as the customer but the diffrent is the additinal attribute that it need is vehicle.
* **deliver:** In this method was used in assign_driver method under DeliveryOrder class, we need an additionl attribute which are item and customer name from the DeliveryOrder class and then print that driver is driving to send item to customer.

The `DeliveryOrder` class supports the following operations which work under Customer class in place_order method:

* **Create Order:** Using the attribute from Customer class and additional attribute in place_order method. Moreover, there is status attribute and the initial setting is 'preparing'

* **assign_driver:** We call the Driver class to use the deliver method. After we used it, we has to update the status to be delivered.

* **summary:** Showing an order summary which is contained by Item, Customer, Status, Driver. Which only attrbute we have to add to use is Driver name which can get from Driver class.

---

## Files

* **`main.py`**: Contains the `Person`/`Customer`/`Driver`/`DeliveryOrder` class definition, including its attributes and methods (Can see in Features part). and A simple script that demonstrates how to use all of these classes which can see in test_system() method.

---

## Requirements

* Python 3.x

---

##  How to Use
Running it in `main.py` file.