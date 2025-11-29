import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")

class Market:
    def __init__(self,budget):
        self.budget=budget
        self.items={"apple":2, "bread":3, "milk":4}

    def buy(self,name,qty):
        if name not in self.items:
            logging.info("Item not found")
            return
        cost = self.items[name] * qty
        if cost > self.budget:
            logging.info("Not enough money")
            return
        self.budget -= cost
        logging.info(f"Bought {qty} {name}. Budget: {self.budget}")

    def add_money(self, amount):
        self.budget += amount
        logging.info(f"Added money. Budget: {self.budget}")

m=Market(20)
m.buy("apple",3)
m.add_money(5)
m.buy("milk",2)






