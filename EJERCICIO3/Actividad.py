#Ejercicio 3 — Registro de Actividades Físicas
# Objetivo: Gestionar actividades físicas generales y extender el modelo a carreras con cálculo de ritmo.
# Modelos del dominio
# Modelo 1 — Actividad
# Datos mínimos
# id_actividad (único).
# nombre (cadena no vacía).
# duracion_min (entero ≥ 1).
# historial_eventos (solo lectura: lista de cambios con fecha, campo modificado, valor anterior/nuevo).
# Operaciones
# actualizar_nombre(nuevo_nombre) → valida no vacío.
# actualizar_duracion(nueva_duracion) → valida ≥ 1, registra cambio en historial.
# Reglas de negocio
# La duración mínima aceptada es 1 minuto.
# Ningún dato puede alterarse directamente; todo cambio pasa por operaciones.
# Cada cambio queda registrado en historial_eventos.

from datetime import datetime
class Actividad:
    def __init__(self, id_actividad, nombre, duracion_min):
        self.id_actividad = id_actividad
        self._nombre = None
        self._duracion_min = None
        self.historial_eventos = []
        self.actualizar_nombre(nombre)
        self.actualizar_duracion(duracion_min)

    @property
    def nombre(self):
        return self._nombre

    @property
    def duracion_min(self):
        return self._duracion_min

    def actualizar_nombre(self, nuevo_nombre):
        if not nuevo_nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if self._nombre is not None:
            self._registrar_evento('nombre', self._nombre, nuevo_nombre)
        self._nombre = nuevo_nombre

    def actualizar_duracion(self, nueva_duracion):
        if nueva_duracion < 1:
            raise ValueError("La duración mínima es 1 minuto.")
        if self._duracion_min is not None:
            self._registrar_evento('duracion_min', self._duracion_min, nueva_duracion)
        self._duracion_min = nueva_duracion

    def _registrar_evento(self, campo, valor_anterior, valor_nuevo):
        evento = {
            'fecha': datetime.now(),
            'campo': campo,
            'valor_anterior': valor_anterior,
            'valor_nuevo': valor_nuevo
        }
        self.historial_eventos.append(evento)