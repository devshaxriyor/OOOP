class dorixona:
    def __init__(self,brend,model,malumoti,):
        self.brend = brend
        self.model = model
        self.malumoti = malumoti
        self.narx = 50


    def malumot_ber(self):
        return f"{self.brend} {self.model}, Malumot:{self.malumoti} {self.narx }ta Bizda hamma dorilarimiz 10 mingdan boshlanid va 100 mingacha dorilar sotiladi."
    
    def mahsulot_kelishi(self ,narx):
        self.narx -= narx
        print(f"Dorilar bizda oz vaqtida keladi va sotiladi:{self.narx} bizda hamma dorilar arzon va sifatli")

    
dorixona1 = dorixona("Trimol"," ichida 40ta dona boladi","boshoriq dori ")    
dorixona2 = dorixona("Kupen", "ichida 60ta dona boladi.","bel va bosh oriq dorisi")
   
   
print(dorixona1.malumot_ber()) 
print(dorixona2.malumot_ber()) 
  
dorixona1.mahsulot_kelishi(23)        
dorixona2.mahsulot_kelishi(12)