class bozor:
    def __init__(self,brend,model,tur,):
        self.brend = brend
        self.model = model
        self.tur = tur
        self.srok = 500


    def malumot_ber(self):
        return f"{self.brend} {self.model}, Tur: {self.tur} {self.srok} ta "
    
    def mahsulot_kelishi(self , srok):
        self.srok -= srok
        print(f"Mahsulot vaqtidan otib ketgan mahsulot:{self.srok}")

    
bozor1 = bozor("Pepsi","2,5","Zer Pepsi")    
bozor2 = bozor("Cola", "1,5","Milliy Cola")
   
   
print(bozor1.malumot_ber()) 
print(bozor2.malumot_ber()) 
  
bozor1.mahsulot_kelishi(23)        
bozor2.mahsulot_kelishi(48)