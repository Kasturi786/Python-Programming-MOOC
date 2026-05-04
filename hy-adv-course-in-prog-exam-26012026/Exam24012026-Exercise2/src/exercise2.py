# Write your solution to exercise 2 here
class Car:
    _current_year = None
    def __init__(self, brand: str, purchase_year: int, purchase_price: int):
        self.brand = brand
        self.purchase_year = purchase_year
        self.purchase_price = purchase_price

        self.__total_kilometers = 0
        self.__total_costs = 0.0  
        self.__additional_expenses = 0.0

        
        if Car._current_year is None or self.purchase_year > Car._current_year:
            Car._current_year = self.purchase_year
    
    def set_year(self, new_year: int):
        
        if Car._current_year is None or new_year > Car._current_year:
            Car._current_year = new_year

    def drive(self, distance_driven: int, cost_per_kilometer: float):

        self.__total_kilometers += distance_driven
        self.__total_costs += distance_driven * cost_per_kilometer

    def add_expense(self, amount: int):

        self.__additional_expenses += amount

    def distance_driven_by_car(self) -> int:
        return self.__total_kilometers

    def current_value(self) -> int:
 
        current_year = Car._current_year if Car._current_year is not None else self.purchase_year

        years_old = max(0, current_year - self.purchase_year)
        value = self.purchase_price * (0.85 ** years_old)
        return int(value)

    def cost_per_kilometer(self) -> float:

        if self.__total_kilometers == 0:
            return 0.0

        depreciation = self.purchase_price - self.current_value()
        total_costs = self.__total_costs + self.__additional_expenses + depreciation
        return total_costs / self.__total_kilometers

    def __str__(self) -> str:
        return f"{self.brand}: purchase year {self.purchase_year}, value {self.current_value()}"


if __name__ == "__main__":
    toyota = Car("Toyota", 2020, 10000)
    print(toyota)
    toyota.drive(100, 0.10)
    print(f"Distance driven with Toyota: {toyota.distance_driven_by_car()}")
    toyota.set_year(2021)
    print(f"Value of Toyota in 2021: {toyota.current_value()}")
    print(toyota)
    print(f"Cost per kilometer for Toyota in 2021: {toyota.cost_per_kilometer()}")
    toyota.set_year(2022)
    print(f"Value of Toyota in 2022: {toyota.current_value()}")
    bmw = Car("BMW", 2023, 20000)
    print(f"Value of Toyota after purchasing BMW: {toyota.current_value()}")
    bmw.drive(200, 0.12)
    bmw.drive(300, 0.13)
    print(f"Distance driven with BMW: {bmw.distance_driven_by_car()}")
    print(f"Cost per kilometer for BMW in 2023: {bmw.cost_per_kilometer()}")
    bmw.add_expense(1000)
    print(f"Cost per kilometer for BMW after a 1000 euro service: {bmw.cost_per_kilometer()}")