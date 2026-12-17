#OOP
# 4 ta ustun
#
#           DATA - Malumot
#           TAYPE - TUR
#           DATATYPE - Malumotlar turi
#
#
#
#  1. Encapulation ( Inkapuleyshn , Inkapsulyatsiya) - Malumotlarni Yaxshiradi va Himoyaladi
#  2. Inheritance  (Inheritens) -  Meros oladi yani bu class
#  3. Polymorphism (Polimfrizm) - Bir xil nomli metodlarni turlicha ishlashada yordam berildi
#  4. Abstarction  (Abstraksiya) - Keraksiz Datalarni Yashiradi
#
#
#
# 
# 
# Class farqi Object yani Class va Obyekt
#
#
# Class - Bu shu loyiha yasalgan real narsa Masalan ,
#           osha chizma boyicha qurilgan aniq bir uy yoki Bmw x3 mashinasi
#
# Object - Bu chizma misol uchun uy chizmasi yoki Bmw X3ni chizmasi shabloni

# 1 . Class(shablon)
class Telfon:
        # Init - Kontruktor(obyectni tugilgan) variyantii
    def __init__(self,brend,model,rang,):
           self.brend = brend
           self.model = model
           self.rang = rang
           self.quvvat = 100

    def malumot_ber(self):
        return f"{self.brend} {self.model}, Rang: {self.rang} {self.quvvat}%"

    def quvvatni_sarflash(self, foiz):
        self.quvvat -= foiz
        print(f"O'yin oynaldi. Qolgan quvvat:{self.quvvat}")

telfon1 = Telfon("APPLE", "Iphone 15", "Ko'k")
telfon2  = Telfon("Samsung", "Samsung s27 ultra" , "Kulrang")

print(telfon1.malumot_ber())
print(telfon1.malumot_ber())

telfon1.quvvatni_sarflash(23)
telfon2.quvvatni_sarflash(45)