class Car:
    def __init__(self, registration_number, model, available=True):
        self.registration_number = registration_number
        self.model = model
        self.available = available

    def display(self):
        status = "available" if self.available else "rented"
        print(f"registration: {self.registration_number}, model: {self.model}, status: {status}")


class CarRentalSystem:
    def __init__(self):
        self.cars = []

    def add_car(self):
        reg_num = input("enter car registration number: ")
        model = input("enter car model: ")
        car = Car(reg_num, model)
        self.cars.append(car)
        print("car added successfully!\n")

    def display_cars(self):
        if not self.cars:
            print("no cars in system.\n")
            return
        print("\ncar list")
        for car in self.cars:
            car.display()
        print()

    def rent_car(self):
        reg_num = input("enter registration number of car to rent: ")
        for car in self.cars:
            if car.registration_number.lower() == reg_num.lower():
                if car.available:
                    car.available = False
                    print(f"You have rented the car {car.model} ({car.registration_number})\n")
                    return
                else:
                    print("car is already rented.\n")
                    return
        print("car not found.\n")

    def return_car(self):
        reg_num = input("enter registration number of car to return: ")
        for car in self.cars:
            if car.registration_number.lower() == reg_num.lower():
                if not car.available:
                    car.available = True
                    print(f"you have returned the car {car.model} ({car.registration_number})\n")
                    return
                else:
                    print("this car was not rented.\n")
                    return
        print("car not found.\n")


rental_system = CarRentalSystem()

while True:
    print("car rental system")
    print("1. add car")
    print("2. display all cars")
    print("3. rent car")
    print("4. return car")
    print("5. exit")

    choice = input("enter your choice: ")

    if choice == "1":
        rental_system.add_car()
    elif choice == "2":
        rental_system.display_cars()
    elif choice == "3":
        rental_system.rent_car()
    elif choice == "4":
        rental_system.return_car()
    elif choice == "5":
        print("exiting car rental system")
        break
    else:
        print("invalid choice\n")
