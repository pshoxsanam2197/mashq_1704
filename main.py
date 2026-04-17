# 1-m
class Talaba:
    def __init__(self, ism, familya, kurs, universitet):
        self.ism = ism
        self.familya = familya
        self. kurs = kurs
        self. universitet = universitet

    def infolar(self):
        print(f"Ism: {self.ism}")
        print(f"Familya: {self.familya}")
        print(f"Kurs: {self.kurs}")
        print(f"Universitet: {self.universitet}")

t1 = Talaba("Azamat", "Tojiyev", "4", "IT-park")
t1.infolar()

# 2-m
class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni, narx):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni
        self.narx = narx

    def get_summary(self):
        print(f"Nomi: {self.nomi}")
        print(f"muallif: {self.muallif}")
        print(f"sahifa_soni: {self.sahifa_soni}")
        print(f"narx: {self.narx}")

    def is_expensive(self, limit):
        if self.narx > limit:
            print("Qimmat")
        else:
            print("Arzon")

k1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 300, 55000)
k1.get_summary()

k1.is_expensive(42000)
k1.is_expensive(85000)

# 3-m
class Avtomobil:
    def __init__(self, model, rang, yil, narx):
        self.model = model
        self.rang = rang
        self.yil = yil
        self.narx = narx

    def get_info(self):
        print(f"Model: {self.model}")
        print(f"Rang: {self.rang}")
        print(f"Yil: {self.yil}")
        print(f"Narx: {self.narx}")

    def get_age(self,current_year ):
        print(self.yil - current_year)

a1 = Avtomobil("Malibu", "qora", 2023, 30000000)
a1.get_info()

a1.get_age(2001)

# 4-m
class Telefon:
    def __init__(self, brand, model, xotira, narx):
        self.brand = brand
        self.model = model
        self.xotira = xotira
        self.narx = narx

# 5-m
class BankAccount:
    def __init__(self, ism, balans, karta_raqam):
        self.ism = ism
        self.balans = balans
        self.karta_raqam = karta_raqam

    def deposit(self, amount):
        self.balans += amount
        print(f"Balans: {self.balans}")

    def withdraw(self, amount):
        self.balans -= amount
        print(f"Balans: {self.balans}")

    def check_balans(self):
        print(f"Hozirgi balans: {self.balans}")

u1 = BankAccount("Azamat", 100000, 9800426532175894)
u1.check_balans()
u1.deposit(5000)
