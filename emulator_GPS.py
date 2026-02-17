#trata de simular un GPS para un dron que entrega comida a domicio de la empresa de rappi
#el utilizan una pila para almacenar el historial de posiciones del dron y poder regresar 
# a su punto de partida.


class Stack:
    def __init__(self):
        self.items = [] # Inicializa la lista interna

    def is_empty(self):
        return len(self.items) == 0 # Verifica si la pila está vacía

    def push(self, item):
        self.items.append(item) # Agrega un elemento a la cima

    def pop(self):
        if not self.is_empty():
            return self.items.pop() # Elimina y devuelve el elemento de la cima
        
#Esta clase guarda la información del punto de partida del dron.
class starting_point: 
    def __init__(self, x, y, name):
        self.x = x
        self.y = y
        self.name = name



class Exploret:
    def __init__(self, name):
        self.name = name # Se alamacena el name del Dron
        self.position = None # Se almacena la posición actual del dron, que seria el punto de inicio, que es None
        self.history = Stack() # Esta es la pila en donde se almacena el historial de posiciones

    # Este metodo es el encargado de mover el dron a un nuevo punto, no sin antes guardar 
    # la posición inicial y actual en la que se encuentra el dron. Guardando la posición en la pila.
    def mover(self, new_point):

        #Guardamos la posición actual en la pila
        if self.position is not None:
            self.history.push(self.position)

        #Se actualiza la posición del dron al nuevo punto
        self.position = new_point

        print(f"{self.name} se ha movido a {new_point.name}")



    #Este metodo se encarga de regresar al dron a su punto de partida
    def Return_to_base(self):
        # Al llegar al destino se elimina la posición actual del dron
        self.position = None
        print(f"--- {self.name} iniciando regreso ---")

        # Los puntos guardados en el metodo mover son necesarios para el regreso del dron
        while not self.history.is_empty():
            punto_anterior = self.history.pop() 
            print(f"Regresando a: {punto_anterior.name}")
        
        print("Has llegado al punto de partida.")
    

if __name__ == "__main__":
    # 1. Creamos al explorador
    heroe = Exploret("Ingenuity")

    # 2. Creamos los puntos del mapa
    start = starting_point(0, 0, "Rappi")
    path = starting_point(10, 20, "puntos de una ciudad")
    final_destination = starting_point(50, 50, "Cliente que pidio comida")

    # 3. Iniciar el viaje 
    heroe.mover(start)
    heroe.mover(path)
    heroe.mover(final_destination)

    # 4. Regresar
    heroe.Return_to_base()
