from abc import ABC, abstractmethod

class GameObject(ABC):
    def __init__(self, id, name, x, y):
        self.id = id
        self.name = name
        self.x = x
        self.y = y

    def getId(self):
        return self.id

    def getName(self):
        return self.name

    def getX(self):
        return self.x

    def getY(self):
        return self.y

#общ возможности
class Attacker(ABC):
    @abstractmethod
    def attack(self, target):
        pass

class Moveable(ABC):
    @abstractmethod
    def moveTo(self, x, y):
        pass

class Unit(GameObject, ABC):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        self.hp = hp

    def getHp(self):
        return self.hp

    def isAlive(self):
        return self.hp > 0

    def receiveDamage(self, dmg):
        self.hp -= dmg
        #если овердамаг
        if self.hp < 0:
            self.hp = 0

class Mage(Unit, Attacker, Moveable):
    def __init__(self, id, name, x, y, hp, dmg):
        super().__init__(id, name, x, y, hp)
        self.dmg = dmg

    def attack(self, target):
        if self.isAlive():
            target.receiveDamage(self.dmg)

    def moveTo(self, x, y):
        if self.isAlive():
            self.x = x
            self.y = y


class Building(GameObject, ABC):
    def __init__(self, id, name, x, y, built=False):
        super().__init__(id, name, x, y)
        self.built = built

    def isBuilt(self):
        return self.built


class Fort(Building, Attacker):
    def __init__(self, id, name, x, y, built, dmg):
        super().__init__(id, name, x, y, built)
        self.dmg = dmg

    def attack(self, target):
        #стрельнет если построена
        if self.isBuilt():
            target.receiveDamage(self.dmg)


class MobileHouse(Building, Moveable):
    def __init__(self, id, name, x, y, built):
        super().__init__(id, name, x, y, built)

    def moveTo(self, x, y):
        if self.isBuilt():
            self.x = x
            self.y = y


#проверяем
m1 = Mage(1, "Маг огня", 0, 0, 100, 25)
m2 = Mage(2, "Маг льда", 5, 5, 60, 15)
fort = Fort(3, "Крепость", 2, 2, True, 30)
house = MobileHouse(4, "Домик", 1, 1, True)

m1.moveTo(3, 4)
print(m1.getName(), "координаты:", m1.getX(), m1.getY())

m1.attack(m2)
print("HP второго мага:", m2.getHp(), "жив:", m2.isAlive())

fort.attack(m2)
print("HP второго мага после крепости:", m2.getHp(), "жив:", m2.isAlive())

house.moveTo(8, 9)
print(house.getName(), "координаты:", house.getX(), house.getY())
print("Построена ли крепость:", fort.isBuilt())

