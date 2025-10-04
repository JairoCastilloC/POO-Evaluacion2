# Ejercicio 5 — Catálogo de Planetas
# Objetivo: Administrar cuerpos celestes en general y extender el modelo a planetas con radio y distancia al sol, incluyendo cálculo de densidad aproximada y comparación de distancias.
# Modelo 1 — Cuerpo Celeste
# Datos mínimos.
# id_celeste (único).
# nombre (cadena no vacía).
# masa_kg (número > 0).
# historial_eventos (solo lectura: fecha/hora, campo modificado, valor anterior/nuevo).
# Operaciones.
# actualizar_nombre(nuevo_nombre) → valida no vacío.
# actualizar_masa(nueva_masa) → valida > 0; registra en historial.
# consultar_ficha() → devuelve datos actuales más últimos eventos.
# Reglas de negocio.
# La masa nunca puede ser ≤ 0.
# El nombre no puede quedar vacío.
# No se permiten cambios directos; todo ajuste debe pasar por operaciones con validación.
# Cada actualización queda registrada en el historial.
# Datos derivados/reportables
# Fecha de última actualización de masa.
# Número de modificaciones realizadas.


from datetime import datetime

class CuerpoCeleste:
    def __init__(self, id_celeste, nombre, masa_kg):
        if not nombre:
            raise ValueError("El nombre no puede quedar vacío.")
        if masa_kg <= 0:
            raise ValueError("La masa debe ser mayor que 0.")
        
        self.id_celeste = id_celeste
        self._nombre = nombre
        self._masa_kg = masa_kg
        self._historial_eventos = []

    @property
    def nombre(self):
        return self._nombre

    @property
    def masa_kg(self):
        return self._masa_kg

    @property
    def historial_eventos(self):
        return self._historial_eventos

    def _registrar_evento(self, campo, valor_anterior, valor_nuevo):
        evento = {
            'fecha_hora': datetime.now().isoformat(),
            'campo_modificado': campo,
            'valor_anterior': valor_anterior,
            'valor_nuevo': valor_nuevo
        }
        self._historial_eventos.append(evento)

    def actualizar_nombre(self, nuevo_nombre):
        if not nuevo_nombre:
            raise ValueError("El nombre no puede quedar vacío.")
        valor_anterior = self._nombre
        self._nombre = nuevo_nombre
        self._registrar_evento('nombre', valor_anterior, nuevo_nombre)

    def actualizar_masa(self, nueva_masa):
        if nueva_masa <= 0:
            raise ValueError("La masa debe ser mayor que 0.")
        valor_anterior = self._masa_kg
        self._masa_kg = nueva_masa
        self._registrar_evento('masa_kg', valor_anterior, nueva_masa)

    def consultar_ficha(self):
        return {
            'id_celeste': self.id_celeste,
            'nombre': self._nombre,
            'masa_kg': self._masa_kg,
            'numero_modificaciones': len(self._historial_eventos),
            'ultimos_eventos': self._historial_eventos[-5:]
        }
