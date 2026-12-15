from abc import ABC, abstractmethod

class Lot(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def show(self):
        pass

class BookLot(Lot):
    def show(self):
        print("Книга:", self.name, "цена:", self.price)

class CoinLot(Lot):
    def show(self):
        print("Монетка:", self.name, "цена:", self.price)

class AuctionCreator(ABC):
    @abstractmethod
    def makeLot(self, name, price):
        pass

class BookAuction(AuctionCreator):
    def makeLot(self, name, price):
        return BookLot(name, price)

class CoinAuction(AuctionCreator):
    def makeLot(self, name, price):
        return CoinLot(name, price)



lot1 = BookAuction().makeLot("Гримуар подгорелый", 2000)
lot2 = CoinAuction().makeLot("Чеканная монета", 7500)

lot1.show()
lot2.show()
