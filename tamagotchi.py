#tamagotchi es como decir un animal, no es un personaje, es cualquier mascota virtual
class Tamagotchi:
    def __init__(self, nombre, color):
        self.nombre = nombre
        self.color = color
        self.salud = 50
        self.felicidad = 50
        self.energia = 50

    def jugar(self):
        print(f"{self.nombre} está jugando ")
        self.felicidad += 10
        self.salud -= 5

    def comer(self):
        print(f"{self.nombre} está comiendo ")
        self.felicidad += 5
        self.salud += 10

    def curar(self):
        print(f"{self.nombre} ha sido curado ")
        self.salud += 20
        self.felicidad -= 5

    def mostrar_estado(self):
        print(f" Estado de {self.nombre}: Salud={self.salud}, Felicidad={self.felicidad}, Energía={self.energia}")
