# Modelo 2 — Carrera
# •
# Incluye todo lo del Modelo 1 y añade control de distancia y cálculo de ritmo.
# Datos adicionales
# •
# distancia_km (decimal > 0).
# •
# eventos_registro (solo lectura: fecha, distancia registrada, duración acumulada).
# Operaciones
# •
# registrar_distancia(nueva_distancia) → valida > 0.
# •
# calcular_ritmo() → devuelve minutos por km (duracion_min / distancia_km).
# Reglas de negocio
# •
# La distancia debe ser positiva.
# •
# Ritmo solo puede calcularse si existe una distancia registrada válida.
# •
# Ni la distancia ni la duración pueden editarse directamente; solo mediante operaciones.
# •
# Cada registro de distancia queda en eventos_registro con fecha/hora.
# Criterios de aceptación mínimos.
# •
# Crear actividad "Yoga" con duración 60 min.
# •
# Intentar crear actividad con duración 0 min → rechazo.
# •
# Crear carrera de 10 km en 50 min.
# •
# calcular_ritmo() devuelve 5 min/km.
# •
# Intentar registrar distancia -3 km → rechazo.
# •
# Actualizar duración de carrera a 55 min → cambio válido, queda en historial_eventos.
# •
# Todo intento de alterar distancia_km directamente debe ser imposible (error o rechazo).
from datetime import datetime
from EJERCICIO3.Actividad import Actividad

class Carrera(Actividad):
    def __init__(self, id_actividad, nombre, duracion_min, distancia_km):
        super().__init__(id_actividad, nombre, duracion_min)
        self._distancia_km = None
        self.eventos_registro = []
        self.registrar_distancia(distancia_km)

    @property
    def distancia_km(self):
        return self._distancia_km

    def registrar_distancia(self, nueva_distancia):
        if nueva_distancia <= 0:
            raise ValueError("La distancia debe ser positiva.")
        self._distancia_km = nueva_distancia
        evento = {
            'fecha': datetime.now(),
            'distancia_registrada': nueva_distancia,
            'duracion_acumulada': self.duracion_min
        }
        self.eventos_registro.append(evento)

    def calcular_ritmo(self):
        if self._distancia_km is None or self._distancia_km == 0:
            raise ValueError("No hay distancia registrada válida.")
        return self.duracion_min / self._distancia_km
# Ejemplo de uso
if __name__ == '__main__':
    # Crear actividad "Yoga" con duración 60 min.
    actividad_yoga = Actividad("1", "Yoga", 60)
    print(f"Actividad creada: {actividad_yoga.nombre} ({actividad_yoga.duracion_min} min)")

    # Intentar crear actividad con duración 0 min → rechazo.
    try:
        actividad_invalida = Actividad("2", "Actividad Invalida", 0)
    except ValueError as e:
        print("Error creación actividad inválida:", e)

    # Crear carrera de 10 km en 50 min.
    carrera = Carrera("3", "Carrera 10K", 50, 10)
    print(f"Carrera creada: {carrera.nombre} ({carrera.duracion_min} min, {carrera.distancia_km} km)")

    # Calcular ritmo
    ritmo = carrera.calcular_ritmo()
    print(f"Ritmo de la carrera: {ritmo} min/km")

    # Intentar registrar distancia -3 km → rechazo.
    try:
        carrera.registrar_distancia(-3)
    except ValueError as e:
        print("Error registro distancia inválida:", e)

    # Actualizar duración de carrera a 55 min → cambio válido, queda en historial_eventos.
    carrera.actualizar_duracion(55)
    print(f"Duración actualizada de la carrera: {carrera.duracion_min} min")

    # Todo intento de alterar distancia_km directamente debe ser imposible (error o rechazo).
    try:
        carrera.distancia_km = 12
    except AttributeError as e:
        print("Error al intentar modificar distancia_km directamente:", e)