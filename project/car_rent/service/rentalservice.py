from dao.datadao import RentalDAO


class RentalService:
    def __init__(self):
        self.dao=RentalDAO()

    def add_car(self, car):
        if car.model.strip() == "":
            return "Car model cannot be empty"
        if car.rate_per_day <= 0:
            return "Rate per day must be greater than 0"
        self.dao.add_car(car)
        return "Car added successfully"

    def get_all_cars(self):
        return self.dao.get_all_cars()

    def add_customer(self, customer):
        if customer.name.strip() == "":
            return "Name cannot be empty"
        if not customer.phone.isdigit() or len(customer.phone) != 10:
            return "Phone number must be exactly 10 digits"
        if self.dao.get_customer_by_phone(customer.phone) is not None:
            return "This phone number is already registered"
        new_id = self.dao.add_customer(customer)
        return "Customer added successfully, ID = " + str(new_id)

    def get_all_customers(self):
        return self.dao.get_all_customers()

    def rent_car(self, customer_id, car_id, days, mode_number):
        if self.dao.get_customer_by_id(customer_id) is None:
            return "Customer not found"
        car = self.dao.get_car_by_id(car_id)
        if car is None:
            return "Car not found"
        if car[3] != "AVAILABLE":
            return "This car is not available right now"
        if days <= 0:
            return "Days must be greater than 0"

        if mode_number == 1:
            mode="CASH"
        elif mode_number == 2:
            mode="UPI"
        elif mode_number == 3:
            mode="CARD"
        else:
            return "Invalid payment mode"

        total=car[2] * days
        rental_id=self.dao.rent_car(customer_id, car_id, days, total, mode)
        if rental_id==0:
            return "Sorry, this car was just rented by someone else"
        return "Car rented successfully. Rental ID = " + str(rental_id) + ", Total = Rs." + str(total)

    def return_car(self, rental_id):
        rental = self.dao.get_rental_by_id(rental_id)
        if rental is None:
            return "Rental not found"
        if rental[2] == "RETURNED":
            return "This car is already returned"
        self.dao.return_car(rental_id, rental[1])
        return "Car returned successfully"

    def get_all_rentals(self):
        return self.dao.get_all_rentals()
