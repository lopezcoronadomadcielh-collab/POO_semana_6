class Vehiculo:
    def __init__(self, marca, color, antiguedad):
        self.marca = marca 
        self.color = color
        self.antiguedad = antiguedad

    def __str__(self):
        return f"""CLASE: Vehículo
ATRIBUTOS
Marca: {self.marca}
Color: {self.color}
Antiguedad: {self.antiguedad}        
"""

    def __repr__(self):
        return f"""CLASE: Vehículo
ATRIBUTOS
Marca: {self.marca} - (string) - not null
Color: {self.color} - (string) - not null
Antiguedad: {self.antiguedad} - (integer) - not null
"""

Vehiculo1 = Vehiculo("Toyota", "Rojo", 55)

print(Vehiculo1)