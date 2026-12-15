import unittest
from unittest.mock import Mock

#класс лота
class Lot:
    def __init__(self, lotId, startPrice=100.0, step=50.0, notifier=None):
        if startPrice < 0:
            raise ValueError("Стартовая цена не может быть меньше 0")
        if step <= 0:
            raise ValueError("Шаг должен быть больше 0")

        self.lotId = lotId
        self.price = float(startPrice)
        self.step = float(step)
        self.leader = None
        self.closed = False
        self.hasBids = False
        self.notifier = notifier


    def makeBid(self, user, amount):
        if self.closed:
            raise RuntimeError("Торги закрыты")
        if amount <= 0:
            raise ValueError("Сумма должна быть больше 0")

        if not self.hasBids:
            if amount < self.price:
                raise ValueError("Ставка ниже стартовой цены")
        else:
            if amount < self.price + self.step:
                raise ValueError("Ставка слишком маленькая")




        self.price = float(amount)
        self.leader = user
        self.hasBids = True

        if self.notifier:
            self.notifier.notify(f"Лот {self.lotId}: ставка {self.price} от {user}")

    def close(self):
        self.closed = True
        if self.notifier:
            self.notifier.notify(f"Лот {self.lotId} закрыт")



#проверка
class SimpleNotif:
    def notify(self, msg):
        print("[Уведомление]", msg)


lot = Lot("L1", 1000, 100, notifier=SimpleNotif())
lot.makeBid("Чижык", 1000)
lot.makeBid("Пыжик", 1150)
lot.close()
print("Итог:", lot.leader, lot.price, lot.closed)





#юнит-тесты
class TestLot(unittest.TestCase):
    def testCreate(self):
        lot = Lot("L1", 1000, 100)
        self.assertEqual(lot.price, 1000.0)
        self.assertIsNone(lot.leader)
        self.assertFalse(lot.closed)

    def testBadCreate(self):
        with self.assertRaises(ValueError):
            Lot("L2", -5, 50)
        with self.assertRaises(ValueError):
            Lot("L3", 500, 0)

    def testBidOk(self):
        mockNotif = Mock()
        lot = Lot("L1", 1000, 100, notifier=mockNotif)

        lot.makeBid("Чижык", 1000)
        self.assertEqual(lot.price, 1000.0)
        self.assertEqual(lot.leader, "Чижык")
        mockNotif.notify.assert_called_once()

    def testBidLowStart(self):
        mockNotif = Mock()
        lot = Lot("L1", 1000, 100, notifier=mockNotif)

        with self.assertRaises(ValueError):
            lot.makeBid("Чижык", 700)

        self.assertIsNone(lot.leader)
        mockNotif.notify.assert_not_called()

    def testBidStep(self):
        lot = Lot("L1", 1000, 100)
        lot.makeBid("Чижык", 1000)

        with self.assertRaises(ValueError):
            lot.makeBid("Пыжик", 1050)

        lot.makeBid("Пыжик", 1100)
        self.assertEqual(lot.price, 1100.0)
        self.assertEqual(lot.leader, "Пыжик")

    def testBidBadSum(self):
        lot = Lot("L1", 1000, 100)
        for val in (0, -100):
            with self.assertRaises(ValueError):
                lot.makeBid("Чижык", val)

    def testBidAfterClose(self):
        mockNotif = Mock()
        lot = Lot("L1", 1000, 100, notifier=mockNotif)
        lot.makeBid("Чижык", 1200)
        lot.close()

        with self.assertRaises(RuntimeError):
            lot.makeBid("Чувачок", 1500)

        self.assertEqual(lot.price, 1200.0)
        self.assertEqual(lot.leader, "Чижык")
        self.assertEqual(mockNotif.notify.call_count, 2)

if __name__ == "__main__":
    unittest.main()
