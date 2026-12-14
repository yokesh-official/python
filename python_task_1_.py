class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    # Getter method
    def get_vehicle_number(self):
        return self.__vehicle_number

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day:", self.rent_per_day)

    def calculate_rent(self, days):
        return self.rent_per_day * days


class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    # Method Overriding
    def display_details(self):
        super().display_details()
        print("Number of Seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    # Method Overriding
    def display_details(self):
        super().display_details()
        print("Battery Capacity:", self.battery_capacity, "kWh")


# Get input from user
vehicle_number = input("Enter Vehicle Number: ")
rent_per_day = int(input("Enter Rent Per Day: "))
number_of_seats = int(input("Enter Number of Seats: "))
battery_capacity = int(input("Enter Battery Capacity: "))
days = int(input("Enter Rental Days: "))

# Create ElectricCar object
e = ElectricCar(vehicle_number, rent_per_day, number_of_seats, battery_capacity)

print("\n--- Electric Car Details ---")
e.display_details()

print("Rental Days:", days)
print("Total Rental Cost:", e.calculate_rent(days))

git commit -m "first commit"