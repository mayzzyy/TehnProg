from abc import ABC, abstractmethod

class FeeStrategy(ABC):
    @abstractmethod
    def calcFee(self, price):
        pass

class FixedFee(FeeStrategy):
    def __init__(self, fee):
        self.fee = fee

    def calcFee(self, price):
        return self.fee

class PercentFee(FeeStrategy):
    def __init__(self, percent):
        self.percent = percent

    def calcFee(self, price):
        return price * self.percent / 100

class PotolokFee(FeeStrategy):
    def __init__(self, percent, maxFee):
        self.percent = percent
        self.maxFee = maxFee

    def calcFee(self, price):
        val = price * self.percent / 100
        # выше лимита не берем
        if val > self.maxFee:
            return self.maxFee
        return val

class LotSale:
    def __init__(self, price, strategy):
        self.price = price
        self.strategy = strategy

    def totalSum(self):
        return self.price + self.strategy.calcFee(self.price)



sale = LotSale(10000, PercentFee(10))
print("С процентом:", sale.totalSum())
sale.strategy = FixedFee(500)
print("С фиксой:", sale.totalSum())
sale.strategy = PotolokFee(15, 1200)
print("С лимитом:", sale.totalSum())
