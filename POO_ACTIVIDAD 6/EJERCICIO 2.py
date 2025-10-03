# Clase padre
class Animal:
    def __init__(self, nombre):
        # Atributo 
        self.nombre = nombre

    def __str__(self):
        return f"Animal: {self.nombre}"


# Clase hija (hereda de Animal)
class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre)  # Usamos super() para heredar atributo de clase Animal = nombre
        self.raza = raza # Insertamos atributo propio de la clase hija Perro

    def __str__(self):
        return f"Perro: {self.nombre} Raza: {self.raza}"
    

#Agregamos objetos
animal1 = Animal("Ballena")
perro1 = Perro("Firulais", "Chihuahua")

#Imprimimos los objetos
print(animal1) 
print(perro1)   