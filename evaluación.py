# ---- CLASES ---- #
from abc import ABC, abstractmethod

class Videojuegos_Zelda(ABC):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal):
        self.__nombre = nombre
        self.__plataforma = plataforma
        self.__año_lanzamiento = año_lanzamiento
        self.__linea_temporal = linea_temporal

    def nombre(self):
        return self.__nombre

    def plataforma(self):
        return self.__plataforma
   
    def año_lanzamiento(self):
        return self.__año_lanzamiento

    def linea_temporal(self):
        return self.__linea_temporal

    @abstractmethod
    def obtener_espada_maestra(self):
        pass

# -- Todo lo que se relaciona con el juego "Zelda: Majora's Mask" -- #
class Zelda_Majoras_Mask(Videojuegos_Zelda):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal, mascaras):
        super().__init__(nombre, plataforma, año_lanzamiento, linea_temporal)
        self.__mascaras = mascaras

    def obtener_espada_maestra(self):
        print("Link debe mejorar su espada dos veces en la herrería en el pueblo de Mountain Village y conseguir el polvo de oro en la carrera de los Goron para obtener la Espada Definitiva")
        return(f"Link mejora su espada dos veces en la herrería en el pueblo de Mountain Village y consigue el polvo de oro en la carrera de los Goron, y con ello obtiene la Espada Definitiva")
   
# -- Todo lo que se relaciona con el juego "Zelda: Wind Waker" -- #
class Zelda_Wind_Waker(Videojuegos_Zelda):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal, islas):
        super().__init__(nombre, plataforma, año_lanzamiento, linea_temporal)
        self.__islas = islas
       
# -- Todo lo que se relaciona con el juego "Zelda: Ocarina of Time" -- #
class Zelda_Ocarina_of_Time(Videojuegos_Zelda):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal, medallones):
        super().__init__(nombre, plataforma, año_lanzamiento, linea_temporal)
        self.__medallones = medallones

# -- Todo lo que se relaciona con el juego "Zelda: Breath of the Wild" -- #
class Zelda_breath_of_the_wild(Videojuegos_Zelda):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal, historia, bestias_divinas):
        super().__init__(nombre, plataforma, año_lanzamiento, linea_temporal)
        self.__historia = historia
        self.__bestias_divinas = bestias_divinas
       
    def get_historia(self):
        return self.__historia
   
    def contar_historia(self):
        print("Link despierta tras 100 años de letargo. Debe recuperar sus recuerdos y salvar a la Princesa Zelda, quien lleva un siglo conteniendo el poder destructivo de Ganon en el Castillo de Hyrule para evitar la destrucción total del reino")

    def matar_bestias(self):
        return print(f"Haz matado a: {self.__bestias_divinas} 50xp")

# -- Todo lo que se relaciona con el juego "Zelda: A Link to the Past" -- #
class Zelda_A_link_to_the_past(Videojuegos_Zelda):
    def __init__(self, nombre, plataforma, año_lanzamiento, linea_temporal, mundo_luz, mundo_oscuro, medallon_coraje, misiones):
        super().__init__(nombre, plataforma, año_lanzamiento, linea_temporal)
        self.__mundo_luz = mundo_luz
        self.__mundo_oscuro = mundo_oscuro
        self.__medallon_coraje = medallon_coraje
        self.__misiones = misiones
        {
            "zelda": False,
            "anciano": False,
            "palacio": False,
            "enemigo": False
        }

    def get_mundo_luz(self):
        return self.__mundo_luz

    def get_mundo_oscuro(self):
        return self.__mundo_oscuro

    def obtener_espada_maestra(self):
        print("Link debe obtener los 3 medallones de la sabiduria, el valor y el poder para poder obtener la Espada Maestra y derrotar a Ganon")
        return (f"Link obtiene el medallon de la sabiduria, el valor y el poder, y con ellos obtiene la Espada Maestra")

    def rescatar_princesa_zelda(self):
        return print("Haz rescatado a la Princesa Zelda")
        self.__misiones["zelda"] = True
   
    def encontrar_anciano_villa (self):
        return print("Haz rescatado al Anciano de la Villa")
        self.__misiones["anciano"] = True
   
    def palacio_del_este (self):
            return print("Haz completado El palacio del Este")
            self.__misiones["palacio"] = True
   
    def eliminar_enemigo (self):
        return print("Haz eliminado al Enemigo")
        self.__misiones["enemigo"] = True

# ---- Medallon Coraje ---- #

    @property
    def medallon_coraje(self):
        if all(self.__misiones.values()):
            return "¡Felicidades! Has obtenido el Medallón del Coraje."
       
        faltantes = [mision for mision, completada in self.__misiones.items() if not completada]
        return f"No puedes obtener el medallon todavia. Te falta completar: {', '.join(faltantes)}."
    
juegos_registrados = []

def mostrar_menu_principal():
    print("\n" + "="*60)
    print("MENÚ PRINCIPAL - VIDEOJUEGOS DE ZELDA")
    print("="*60)
    print("1. Registrar un nuevo juego de Zelda")
    print("2. Ver todos los juegos registrados")
    print("3. Salir")
    print("="*60)

def registrar_juego():
    print("\nREGISTRO DE JUEGO DE ZELDA")
    print("-" * 40)
    nombre = input("Ingrese el nombre del juego de Zelda: ")
    plataforma = input("Ingrese la plataforma: ")
    año_lanzamiento = input("Ingrese el año de lanzamiento: ")
    linea_temporal = input("Ingrese la línea temporal a la que pertenece: ")
   
    juego = {
        "nombre": nombre,
        "plataforma": plataforma,
        "año": año_lanzamiento,
        "linea_temporal": linea_temporal
    }
   
    juegos_registrados.append(juego)
   
    print(f"\n¡Juego registrado exitosamente!")
    print(f"   Nombre: {nombre}")
    print(f"   Plataforma: {plataforma}")
    print(f"   Año: {año_lanzamiento}")
    print(f"   Línea Temporal: {linea_temporal}")

def ver_juegos_registrados():
    if len(juegos_registrados) == 0:
        print("\nNo hay juegos registrados aún.")
        return
   
    print("\n" + "="*60)
    print("JUEGOS REGISTRADOS")
    print("="*60)
   
    for i, juego in enumerate(juegos_registrados, 1):
        print(f"\n{i}. {juego['nombre']}")
        print(f"   Plataforma: {juego['plataforma']}")
        print(f"   Año: {juego['año']}")
        print(f"   Línea Temporal: {juego['linea_temporal']}")
   
    print("\n" + "="*60)
    print(f"Total de juegos registrados: {len(juegos_registrados)}")
    print("="*60)

def menu_interactivo():
    print("\n" + "="*60)
    print("ACCIONES DISPONIBLES")
    print("="*60)
    print("1. Zelda: Majora's Mask")
    print("2. Zelda: Wind Waker")
    print("3. Zelda: Ocarina of Time")
    print("4. Zelda: Breath of the Wild")
    print("5. Zelda: A Link to the Past")
    print("6. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    if opcion == "1":
        menu_majoras_mask()
    elif opcion == "2":
        menu_wind_waker()
    elif opcion == "3":
        menu_ocarina_of_time()
    elif opcion == "4":
        menu_breath_of_the_wild()
    elif opcion == "5":
        menu_link_to_the_past()
    elif opcion == "6":
        return
    else:
        print("Opción no válida")

def menu_majoras_mask():
    print("\n" + "="*60)
    print("ZELDA: MAJORA'S MASK")
    print("="*60)
    print("1. Obtener Espada Maestra")
    print("2. Ver Máscaras")
    print("3. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    if opcion == "1":
        game = Zelda_Majoras_Mask("Zelda: Majora's Mask", "Nintendo 64", 2000, "Paralela", 24)
        print(f"\n{game.obtener_espada_maestra()}")
    elif opcion == "2":
        print("\nMáscaras disponibles: Máscara de Verdad, Máscara Deku, Máscara Goron, Máscara Zora, etc.")
    elif opcion == "3":
        return
    else:
        print("Opción no válida")

def menu_wind_waker():
    print("\n" + "="*60)
    print("ZELDA: WIND WAKER")
    print("="*60)
    print("1. Ver información del juego")
    print("2. Ver Islas")
    print("3. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    if opcion == "1":
        game = Zelda_Wind_Waker("Zelda: Wind Waker", "GameCube", 2002, "Héroes", 5)
        print(f"\nNombre: {game.nombre()}")
        print(f"Plataforma: {game.plataforma()}")
        print(f"Año: {game.año_lanzamiento()}")
    elif opcion == "2":
        print("\nIslas principales: Isla Dreamer, Isla Forestera, Isla del Fuego, Isla del Hielo...")
    elif opcion == "3":
        return
    else:
        print("Opción no válida")

def menu_ocarina_of_time():
    print("\n" + "="*60)
    print("ZELDA: OCARINA OF TIME")
    print("="*60)
    print("1. Ver información del juego")
    print("2. Ver Medallones")
    print("3. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    if opcion == "1":
        game = Zelda_Ocarina_of_Time("Zelda: Ocarina of Time", "Nintendo 64", 1998, "Principal", 6)
        print(f"\nNombre: {game.nombre()}")
        print(f"Plataforma: {game.plataforma()}")
        print(f"Año: {game.año_lanzamiento()}")
    elif opcion == "2":
        print("\nMedallones: Fuego, Agua, Espíritu, Luz, Sombra, Bosque")
    elif opcion == "3":
        return
    else:
        print("Opción no válida")

def menu_breath_of_the_wild():
    print("\n" + "="*60)
    print("ZELDA: BREATH OF THE WILD")
    print("="*60)
    print("1. Contar Historia")
    print("2. Matar Bestias Divinas")
    print("3. Ver información del juego")
    print("4. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    game = Zelda_breath_of_the_wild("Zelda: Breath of the Wild", "Nintendo Switch", 2017, "Principal", "Link despierta...", 4)
   
    if opcion == "1":
        game.contar_historia()
    elif opcion == "2":
        game.matar_bestias()
    elif opcion == "3":
        print(f"\nNombre: {game.nombre()}")
        print(f"Plataforma: {game.plataforma()}")
        print(f"Año: {game.año_lanzamiento()}")
    elif opcion == "4":
        return
    else:
        print("Opción no válida")

def menu_link_to_the_past():
    print("\n" + "="*60)
    print("ZELDA: A LINK TO THE PAST")
    print("="*60)
    print("1. Obtener Espada Maestra")
    print("2. Rescatar Princesa Zelda")
    print("3. Encontrar Anciano de la Villa")
    print("4. Palacio del Este")
    print("5. Eliminar Enemigo")
    print("6. Ver Medallón del Coraje")
    print("7. Volver")
    print("="*60)
   
    opcion = input("Seleccione una opción: ")
   
    misiones = {"zelda": False, "anciano": False, "palacio": False, "enemigo": False}
    game = Zelda_A_link_to_the_past("Zelda: A Link to the Past", "SNES", 1991, "Principal", "Luz", "Oscuro", "Coraje", misiones)
   
    if opcion == "1":
        print(f"\n{game.obtener_espada_maestra()}")
    elif opcion == "2":
        game.rescatar_princesa_zelda()
    elif opcion == "3":
        game.encontrar_anciano_villa()
    elif opcion == "4":
        game.palacio_del_este()
    elif opcion == "5":
        game.eliminar_enemigo()
    elif opcion == "6":
        print(f"\n{game.medallon_coraje}")
    elif opcion == "7":
        return
    else:
        print("Opción no válida")


# ---- PROGRAMA PRINCIPAL ---- #

def main():
    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ")
       
        if opcion == "1":
            registrar_juego()
        elif opcion == "2":
            ver_juegos_registrados()
            while True:
                submenu = input("\n¿Desea explorar juegos específicos? (s/n): ").lower()
                if submenu == 's':
                    menu_interactivo()
                else:
                    break
        elif opcion == "3":
            print("\n¡Gracias por jugar! Hasta luego.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
