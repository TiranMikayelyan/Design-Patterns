class Pizza:
    def get_price(self):
        return 1000

class CheeseDecorator:
    def __init__(self, pizza):
        self.pizza = pizza

    def get_price(self):
        return self.pizza.get_price() + 200

class MushroomDecorator:
    def __init__(self, pizza):
        self.pizza = pizza

    def get_price(self):
        return self.pizza.get_price() + 150

pizza = Pizza()
pizza = CheeseDecorator(pizza)
pizza = MushroomDecorator(pizza)

print(pizza.get_price())  # 1350
