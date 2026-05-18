class Kassa:
    def __init__(self, money):
        self.money = money

    def top_up(self, x):
        self.money += x

    def count_1000(self):
        print("Целых тысяч в кассе:", self.money // 1000)

    def take_away(self, x):
        if x > self.money:
            raise ValueError("Недостаточно денег")
        self.money -= x


kassa = Kassa(3500)

print("В кассе:", kassa.money)

kassa.top_up(1500)
print("После пополнения:", kassa.money)

kassa.count_1000()

kassa.take_away(2000)
print("После снятия:", kassa.money)

kassa.count_1000()

try:
    kassa.take_away(10000)
except ValueError as error:
    print(error)