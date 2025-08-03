from tamagotchi import Tamagotchi

class Mametchi(Tamagotchi):
    def __init__(self, nombre, color):
        super().__init__(nombre, color)
        self.energia = 70  # Mametchi comienza con más energía

    
