from abc import ABC, abstractmethod

# Abstract Class CAR
class Car(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model
        print(f"Car created: {self.make} {self.model}")

    @abstractmethod
    def display_info(self):
        pass

# BMW Class
class BMW(Car):
    def __init__(self, model, series):
        super().__init__("BMW", model)
        self.series = series

    #Method Overriding
    def display_info(self):
        print(f"BMW Series: {self.series}, Model: {self.model}")

# Mercedes Class
class Mercedes(Car):
    #class variables
    nam = "Mercedes"
    additionalSeries = []

    #class methods
    def __init__(self, make, model):
        []
    def __init__(self, model, series):
        super().__init__("Mercedes", model)
        self.series = series

    # Method Overriding
    def display_info(self):
        print(f"Mercedes Series: {self.series}, Model: {self.model}")

    # Method Overloading
    def car_features(self,*s):

        for x in s:
            if x == "Series 1":
                print("Mercedes Series 1 features: Compact design, efficient performance.")
            elif x == "Series 2":
                print("Mercedes Series 2 features: Stylish design, advanced technology.")
            elif x == "Series 3":
                print("Mercedes Series 3 features: Sporty design, powerful performance.")
            else :
                print(f"Mercedes {x} features: Not available.")
                Mercedes.additionalFeatuerNotification(x)

    #Class method
    @classmethod
    def additionalFeatuerNotification(cls, s):
        cls.additionalSeries.append(s)
        print(f"Mercedes {s} features: Added to additional series.", cls.additionalSeries)

    @staticmethod
    def getInfo():
        print("Class Info: Mercedes - Luxury automobile manufacturer")
        print("Available Series: Series 1, Series 2, Series 3")

# Hybrid Class
class HybridCar(BMW,Mercedes):
    def __init__(self, model, series):
        super().__init__(model, series)

    def display_info(self):
        super().display_info()
        print(f"Hybrid Car Series: {self.series}, Model: {self.model}")



#===========================CALL=============================
# -----------------Call BMW class and its methods
print(f"\n--- BMW CAR Method Example ---")

my_bmw = BMW("X5", "Series 5")
my_bmw.display_info()



# -----------------Call Mercedes class and its methods
print(f"\n--- Mercedes CAR Method Example ---")

my_mercedes = Mercedes("M4", "Mercedes Series 5")
my_mercedes.display_info()
my_mercedes.car_features('series 1', 'Series 2')
my_mercedes.car_features('series 3', 'Series 2')

# ------------------Call static method - can be called from class or instance
print("\n--- Static Method Example ---")
Mercedes.getInfo()  # Call from class
print()
my_mercedes.getInfo()  # Call from instance


# -------------------Call Hybrid car --- multiple inheritence expect to accept leftmost parent
print(f"\n--- Hybrid CAR Method Example ---")
hybridCar = HybridCar(my_bmw.model, my_mercedes.series)
hybridCar.display_info()


