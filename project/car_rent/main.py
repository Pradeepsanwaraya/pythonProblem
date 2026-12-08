from service.rentalservice import RentalService
from model.car import Car
from model.customer import Customer

service=RentalService()

while True:
    print()
    print("1. Add car")
    print("2. Show all cars")
    print("3. Add customer")
    print("4. Show all customers")
    print("5. Rent a car")
    print("6. Return a car")
    print("7. Show all rentals")
    print("8. Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        model=input("Enter car model: ")
        rate=int(input("Enter rate per day (Rs): "))
        car=Car(model, rate)
        print(service.add_car(car))

    elif choice==2:
        rows=service.get_all_cars()
        if len(rows)==0:
            print("No cars found")
        for row in rows:
            print("ID:", row[0], "Model:", row[1], "Branch:", row[2], "Rate per day: Rs.", row[3], "Status:", row[4])

    elif choice==3:
        name=input("Enter customer name: ")
        phone=input("Enter phone (10 digits): ")
        customer=Customer(name, phone)
        print(service.add_customer(customer))

    elif choice==4:
        rows=service.get_all_customers()
        if len(rows)==0:
            print("No customers found")
        for row in rows:
            print("ID:", row[0], "Name:", row[1], "Phone:", row[2])

    elif choice==5:
        customer_id=int(input("Enter customer id: "))
        car_id=int(input("Enter car id: "))
        days=int(input("Enter number of days: "))
        print("Payment mode: 1. CASH  2. UPI  3. CARD")
        mode_number=int(input("Enter payment mode: "))
        print(service.rent_car(customer_id, car_id, days, mode_number))

    elif choice==6:
        rental_id=int(input("Enter rental id: "))
        print(service.return_car(rental_id))

    elif choice==7:
        rows=service.get_all_rentals()
        if len(rows)==0:
            print("No rentals found")
        for row in rows:
            print("Rental ID:", row[0], "Customer:", row[1], "Car:", row[2], "Start:", row[3], "Days:", row[4], "Total: Rs.", row[5], "Status:", row[6])

    elif choice==8:
        print("Exit!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 8")
