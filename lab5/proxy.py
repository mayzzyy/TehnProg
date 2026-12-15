from abc import ABC, abstractmethod

class LotView(ABC):
    @abstractmethod
    def openLot(self):
        pass

class RealPrivateLot(LotView):
    def __init__(self, title, startPrice):
        self.title = title
        self.startPrice = startPrice

    def openLot(self):
        print(f"Открыт закрытый лот: '{self.title}', старт от {self.startPrice} руб.")

class PrivateLotProxy(LotView):
    def __init__(self, lot, hasVip):
        self.lot = lot
        self.hasVip = hasVip

    def openLot(self):
        #без VIP доступа закрытый лот не покажется
        if not self.hasVip:
            print("Доступ закрыт: нужен VIP статус для просмотра лота")
            return
        self.lot.openLot()




secretLot = RealPrivateLot("Граненый стакан", 50000)

p1 = PrivateLotProxy(secretLot, False)
p1.openLot()

p2 = PrivateLotProxy(secretLot, True)
p2.openLot()
