class Item:
    def __init__(self):
        self.title = "хз"
        self.start = 0
        self.step = 50
        self.owner = None

class ItemBuilder:
    def __init__(self):
        self.item = Item()

    def addTitle(self, title):
        self.item.title = title
        return self

    def addStartPrice(self, price):
        self.item.start = price
        return self

    def addStep(self, step):
        self.item.step = step
        return self

    def getResult(self):
        return self.item




b = ItemBuilder()
b.addTitle("манга берсерк")
b.addStartPrice(3000)
b.addStep(200)
res = b.getResult()

print(res.title, res.start, res.step)
