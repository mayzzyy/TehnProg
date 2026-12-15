class Lot:
    def __init__(self, title, price):
        self.title = title
        self.price = price

class LotIterator:
    def __init__(self, lots):
        self.lots = lots
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.lots):
            raise StopIteration
        item = self.lots[self.index]
        self.index += 1
        return item

class Catalog:
    def __init__(self):
        self.lots = []

    def addLot(self, lot):
        self.lots.append(lot)

    def __iter__(self):
        return LotIterator(self.lots)



cat = Catalog()
cat.addLot(Lot("Крутой желудь", 12000))
cat.addLot(Lot("Чипсы со вкусом скитлс", 3500))
cat.addLot(Lot("Ролексы", 8000))

for lot in cat:
    print(lot.title, "-", lot.price)
