from persona import Persona
from tamagotchi import Tamagotchi

mametchi = Tamagotchi(nombre="Mametchi", color="Amarillo")
persona1= Persona(nombre="Linwi", apellido="Vargas", tamagotchi=mametchi)

persona1.jugar_con_tamagotchi()
persona1.darle_comida()
persona1.curarlo()
mametchi.mostrar_estado()
