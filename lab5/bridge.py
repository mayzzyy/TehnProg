from abc import ABC, abstractmethod

class Sender(ABC):
    @abstractmethod
    def send(self, text):
        pass

class EmailSender(Sender):
    def send(self, text):
        print("Письмо на почту:", text)

class SmsSender(Sender):
    def send(self, text):
        print("Смска:", text)

class AuctionNotice:
    def __init__(self, sender):
        self.sender = sender

    def notify(self, lotName):
        pass

class StartNotice(AuctionNotice):
    def notify(self, lotName):
        self.sender.send(f"Начались торги по лоту '{lotName}'")

class WinNotice(AuctionNotice):
    def notify(self, lotName):
        self.sender.send(f"Поздравляем вы выиграли лот '{lotName}'")




n1 = StartNotice(EmailSender())
n1.notify("Наггетс")

n2 = WinNotice(SmsSender())
n2.notify("Носок марио")
