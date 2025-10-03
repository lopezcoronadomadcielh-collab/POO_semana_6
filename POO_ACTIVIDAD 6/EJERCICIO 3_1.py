from abc import ABC, abstractmethod

#Crar una clase abstracta.
class Autor(ABC):
    @abstractmethod #Usar @abstractmethod para activarlo.
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def identificarse(self): #Creando un método para clase Autor. 
        pass #En este caso se puede utilizar pass ya que este método no se utilizará.

#Crear una clase desde la clase abstracta Autor.
class Escritor(Autor):
    def __init__(self, nombre, apellido, seudonimo):
        super().__init__(nombre, apellido) #Usamos super() para heredar atributo de clase Autor = nombre, apellido.
        self.seudonimo = seudonimo
 
    def identificarse(self): #Creando un método para clase Escritor.
        return f"Hola soy el escritor {self.seudonimo}"
    
Escritor1 = Escritor("Juan", "Rodríguez", "Juro") #Creando un objeto para Escritor.

print(Escritor1.identificarse()) #Imprimir el objeto creado.