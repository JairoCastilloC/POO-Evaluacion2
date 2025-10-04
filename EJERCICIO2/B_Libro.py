# Modelo 2 — Libro
# Incluye todo lo del Modelo 1 y añade control de lectura por páginas.
# Datos adicionales
# paginas_totales (> 0).
# paginas_leidas (inicia en 0).
# eventos_lectura (solo lectura: fecha, páginas leídas, acumulado).
# Operaciones
# leer(paginas) → incrementa paginas_leidas.
# consultar_progreso() → devuelve % leído (paginas_leidas / paginas_totales × 100).
# Reglas de negocio
# paginas_leidas siempre debe estar entre 0 y paginas_totales.
# No se pueden leer páginas negativas ni más que las restantes.
# paginas_totales no puede cambiarse una vez creado el libro.
# Toda lectura queda registrada en eventos_lectura con fecha.
# Criterios de aceptación mínimos.
# Crear publicación "Don Quijote" con año 1605.
# Intentar crear publicación con año 1400 → rechazo.
# Crear libro "Cien años de soledad" con 500 páginas.
# leer(120) → paginas_leidas = 120, progreso = 24%.
# leer(400) → rechazo, no puede superar total.
# consultar_progreso() muestra porcentaje redondeado.
# actualizar_año(1967) en el libro → cambio válido, queda en historial_eventos.
# Todo intento de alterar paginas_leidas o paginas_totales directamente debe ser imposible (error o rechazo).


from datetime import datetime
from EJERCICIO2.A_Publicacion import Publicacion

class Libro(Publicacion):
    def __init__(self, idpublicacion, titulo, año, paginas_totales):
        super().__init__(idpublicacion, titulo, año)
        
        if paginas_totales <= 0:
            raise ValueError("El número de páginas totales debe ser mayor que 0.")
        
        self.paginas_totales = paginas_totales
        self.paginas_leidas = 0
        self.eventos_lectura = []
    
    def leer(self, paginas):
        if paginas <= 0:
            print("❌ No se pueden leer páginas negativas o cero.")
            return
        
        if self.paginas_leidas + paginas > self.paginas_totales:
            print(f"❌ No se pueden leer más de {self.paginas_totales - self.paginas_leidas} páginas restantes.")
            return
        
        paginas_antes = self.paginas_leidas
        self.paginas_leidas += paginas
        
        evento = {
            'fecha': datetime.now(),
            'paginas_leidas': paginas,
            'acumulado': self.paginas_leidas
        }
        self.eventos_lectura.append(evento)
        
        print(f"✅ Has leído {paginas} páginas. Total leído: {self.paginas_leidas}/{self.paginas_totales}.")
    
    def consultar_progreso(self):
        progreso = (self.paginas_leidas / self.paginas_totales) * 100
        return round(progreso, 2)

