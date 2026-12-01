
class Automovil:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Año:", self.año)

    def encender(self):
        print("El automóvil", self.modelo, "está encendido.")


auto1 = Automovil("Toyota", "Corolla", 2022)
auto2 = Automovil("Chevrolet", "Spark", 2020)

print("=== AUTOMÓVIL 1 ===")
auto1.mostrar_informacion()
auto1.encender()

print()

print("=== AUTOMÓVIL 2 ===")
auto2.mostrar_informacion()
auto2.encender()
