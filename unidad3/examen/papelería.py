class cuaderno:
    def __init__(self, existencia, precio):
        self.existencia = existencia
        self.precio = precio        

    def total(self):
        return f"Tengo {self.existencia} cuadernos y cada uno cuesta ${self.precio}."

    def vender(self, cantidad):
        if cantidad <= self.existencia:
            self.existencia -= cantidad
            return f"Se han vendido {cantidad} cuadernos. Quedan {self.existencia} cuadernos en existencia."
        else:
            return "No hay suficiente existencia para vender esa cantidad."

    
class pluma:
    def __init__(self, existencia, precio):
        self.existencia = existencia
        self.precio = precio        

    def total(self):
        return f"Tengo {self.existencia} plumas y cada una cuesta ${self.precio}."

    def vender(self, cantidad):
        if cantidad <= self.existencia:
            self.existencia -= cantidad
            return f"Se han vendido {cantidad} plumas. Quedan {self.existencia} plumas en existencia."
        else:
            return "No hay suficiente existencia para vender esa cantidad."

     


#ventas 
m1 = cuaderno(10, 45)
m2 = pluma(3, 12)
m1.vender(4)
m2.vender(5)

print(m1.total())
print(m2.total())
