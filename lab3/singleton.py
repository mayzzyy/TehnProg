class Auction:
    _inst = None

    def __new__(cls):
        if cls._inst is None:
            cls._inst = super().__new__(cls)
            cls._inst.bids = []
        return cls._inst


a = Auction()
b = Auction()
#список ставок
a.bids.append(("Гоша", 1000))
a.bids.append(("Евлампий", 1500))

print(b.bids)
print("проверяем -", a is b)


