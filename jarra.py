class Jarra:
    def __init__ (self, capacidad : int, contenido : int = 0):
        self.capacidad = capacidad
        self.contenido = contenido

    def llenar (self):
        self.contenido = self.capacidad

    def vaciar (self):
        self.contenido = 0

    def servir (self, cantidad : int):
        if cantidad > self.contenido:
            raise ValueError("Cantidad insuficiente")
        self.contenido -= cantidad

    def llenar_desde (self, jarra : Jarra):
        if (self.contenido == 0 and jarra.contenido == 0) or (self.contenido == self.capacidad and jarra.contenido == self.capacidad):
            pass
        elif self.capacidad - self.contenido <= jarra.contenido:
            self.llenar()
            jarra.servir(self.capacidad - self.contenido) 
        elif self.capacidad - self.contenido > jarra.contenido:
            self.contenido += jarra.contenido
            jarra.vaciar()

    def __str__ (self):
        return f"Jarra[Capacidad = {self.capacidad} | Contenido = {self.contenido}]"

"""
1. Crea dos jarras, ambas vacías y con 500 y 1000 de capacidad.
2. Llena ambas jarras.
3. Vacía la segunda jarra.
4. Sirve 200 de la primera jarra.
5. Llena la segunda jarra desde la primera."""

jarra1 = Jarra(500)
jarra2 = Jarra(1000)
jarra1.llenar() # jarra1 tiene 500
jarra2.llenar() # jarra2 tiene 1000
jarra2.vaciar() # jarra2 tiene 0
jarra1.servir(200) # jarra1 tiene 300
jarra2.llenar_desde(jarra1) # jarra2 tiene 300 y jarra1 tiene 0
print(jarra1)
print(jarra2)