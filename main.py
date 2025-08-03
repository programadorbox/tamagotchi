from persona import Persona
from personajes import Mametchi

# mi_mascota es una instancia de Mametchi, que hereda de Tamagotchi.
mi_mascota = Mametchi(nombre="Mametchi", color="Amarillo")

# Crear una persona con esa mascota
usuario = Persona(nombre="Sofía", apellido="Reyes", tamagotchi=mi_mascota)

# Acciones
usuario.darle_comida()
usuario.jugar_con_tamagotchi()
usuario.curarlo()


# Estado final
mi_mascota.mostrar_estado()
