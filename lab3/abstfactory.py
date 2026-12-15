from abc import ABC, abstractmethod

class Ticket(ABC):
    @abstractmethod
    def show(self):
        pass

class Payment(ABC):
    @abstractmethod
    def pay(self, summa):
        pass

class Vipticket(Ticket):
    def show(self):
        print("Пропуск в VIPку")

class VipPayment(Payment):
    def pay(self, summa):
        print(f"Оплата по счету для VIP: {summa} руб.")

class Standartticket(Ticket):
    def show(self):
        print("Обычный билет в общий зал")

class CashPayment(Payment):
    def pay(self, summa):
        print(f"Оплата наличными на кассе: {summa} руб.")

class AuctionFactory(ABC):
    @abstractmethod
    def getTicket(self):
        pass

    @abstractmethod
    def getPayment(self):
        pass

class VipAuctionFactory(AuctionFactory):
    def getTicket(self):
        return Vipticket()

    def getPayment(self):
        return VipPayment()

class RegularAuctionFactory(AuctionFactory):
    def getTicket(self):
        return Standartticket()

    def getPayment(self):
        return CashPayment()

def startParticipation(factory, bid):
    ticket = factory.getTicket()
    payment = factory.getPayment()
    ticket.show()
    payment.pay(bid)



#проверочка
print("билетик для себя")
startParticipation(VipAuctionFactory(), 15000)
print("билетик для тещи")
startParticipation(RegularAuctionFactory(), 3000)

