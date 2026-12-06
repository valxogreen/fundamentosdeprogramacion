rom abc import ABC, abstractmethod

class Boleto(ABC):
    def __init__(self, pelicula):
        self.pelicula = pelicula

    @abstractmethod
    def precio(self):
        pass

class General(Boleto):
    def precio(self):
        return 80

class Estudiante(Boleto):
    def precio(self):
        return 50

class VIP(Boleto):
    def precio(self):
        return 150


boletos = [General("Coco"), Estudiante("Coco"), VIP("Coco")]
total = 0
for b in boletos:
    print(f"{type(b).__name__}: ${b.precio()}")
    total += b.precio()      
print(f"Total de la compra: ${total}")

try:
    extra = Boleto("Coco")
except TypeError as error:
    print("Error:", error)
