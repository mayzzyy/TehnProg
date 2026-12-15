from abc import ABC, abstractmethod

class BidCheck(ABC):
    def __init__(self, nextCheck=None):
        self.nextCheck = nextCheck

    def handle(self, bid):
        if not self.check(bid):
            return False
        if self.nextCheck:
            return self.nextCheck.handle(bid)
        return True

    @abstractmethod
    def check(self, bid):
        pass

class AmountCheck(BidCheck):
    def check(self, bid):
        if bid["amount"] <= 0:
            print("Ставка должна быть больше нуля")
            return False
        return True

class BalanceCheck(BidCheck):
    def check(self, bid):
        if bid["balance"] < bid["amount"]:
            print("Недостаточно вечно зеленых на счете")
            return False
        return True

class StepCheck(BidCheck):
    def check(self, bid):
        if bid["amount"] < bid["minBid"]:
            print("Ставка меньше минимальной")
            return False
        return True



chain = AmountCheck(BalanceCheck(StepCheck()))

bid1 = {"user": "Гоша", "amount": 5000, "balance": 8000, "minBid": 3000}
bid2 = {"user": "Саске", "amount": 9000, "balance": 4000, "minBid": 3000}
bid3 = {"user": "Пэтрик", "amount": 2000, "balance": 7000, "minBid": 3000}

print("Ставка 1 прошла:", chain.handle(bid1))
print("Ставка 2 прошла:", chain.handle(bid2))
print("Ставка 3 прошла:", chain.handle(bid3))
