class Empleado:
   def __init__(self, nombre, sueldo):
    self.nombre = nombre
    self.sueldo = sueldo
   def presentarse(self):
    print(f"Soy {self.nombre} y gano ${self.sueldo}")
class Cocinero(Empleado):
    def __init__(self, nombre, sueldo, especialidad):
        super().__init__(nombre, sueldo)
        self.especialidad = especialidad

    def cocinar(self):
        print(f"{self.nombre} prepara {self.especialidad}")


class Cajero(Empleado):
    def __init__(self, nombre, sueldo, num_caja):
        super().__init__(nombre, sueldo)
        self.num_caja = num_caja

    def cobrar(self, monto):
        print(f"{self.nombre} cobra ${monto} en la caja {self.num_caja}")
# Prueba
luis = Cocinero("Luis", 9000, "chilaquiles")
marta = Cajero("Marta", 8000, 2)
luis.presentarse()
luis.cocinar()
marta.presentarse()
marta.cobrar(150)
