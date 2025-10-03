from abc import ABC, abstractmethod

#Crar una clase abstracta.
class Instrumento(ABC):
    @abstractmethod #Usar @abstractmethod para activarlo.
    def __init__(self, marca):
        self.marca = marca

    @abstractmethod #Creando un método para clase Instrumento.
    def tocar(self):
        pass #Utilizando pass ya que este método no se ejecutará.


#Crear una clase desde la clase abstracta Instrumento.
class Guitarra(Instrumento):
    def __init__(self, marca, cuerdas):
        super().__init__(marca) #Utilizar super() para heredar atributo de clase Instrumento = marca.
        self.cuerdas = cuerdas

    def tocar(self):
        return f"La guitarra de {self.marca} con {self.cuerdas} cuerdas está sonando"


#Crear un objeto de Guitarra
guitarra1 = Guitarra("Yamaha", 6)

#Imprimir el resultado
print(guitarra1.tocar())
