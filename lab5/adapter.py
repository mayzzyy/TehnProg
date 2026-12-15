from abc import ABC, abstractmethod

class PriceCheck(ABC):
    @abstractmethod
    def getValue(self, price):
        pass

class OldService:
    def calcEstimate(self, rub):
        #накид за редкость
        return rub * 1.15

class ValAdapter(PriceCheck):
    def __init__(self, service):
        self.service = service

    def getValue(self, price):
        return self.service.calcEstimate(price)


oldService = OldService()
appraiser = ValAdapter(oldService)


basePrice = 10000
print("Cтоимость лота после оценки:", appraiser.getValue(basePrice))


