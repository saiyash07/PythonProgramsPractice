class Car:
    def _init_(self,brand,price):
        self.__brand=brand      
        self.__price=price     

car1 = Car ("BMW",50000)

print(car1.brand)
print(car1.price)