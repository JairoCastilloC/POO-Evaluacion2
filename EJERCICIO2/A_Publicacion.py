# Ejercicio 2 — Club de Lectura
# Objetivo: Gestionar publicaciones con validación de año y extender el modelo a libros con control de páginas y progreso de lectura.
# Modelos del dominio.
# Modelo 1 — Publicación
# Datos mínimos
# id_publicacion (único).
# titulo (cadena no vacía).
# anio (≥ 1450).
# historial_eventos (solo lectura: lista de cambios con fecha, campo modificado, valor anterior/nuevo).
# Operaciones
# actualizar_titulo(nuevo_titulo) → valida que no sea vacío.
# actualizar_anio(nuevo_anio) → valida ≥ 1450; registra en historial.
# Reglas de negocio
# El anio debe ser ≥ 1450 (inicio de la imprenta moderna).
# titulo no puede quedar vacío.
# Ningún campo puede alterarse directamente; todo cambio pasa por operaciones.
# Cada cambio queda en historial_eventos con fecha/hora.



from datetime import datetime

class Publicacion:
    def __init__(self, idpublicacion, titulo, año):
        if not titulo:
            raise ValueError("El título no puede quedar vacío.")
        if año < 1450:
            raise ValueError("El año debe ser 1450 o posterior (inicio de la imprenta moderna).")
        self.idpublicacion = idpublicacion
        self._titulo = titulo
        self._año = año
        self.historialeventos = []

    @property
    def titulo(self):
        return self._titulo

    @property
    def año(self):
        return self._año

    def _registrar_evento(self, campo, valoranterior, valornuevo):
        evento = {
            'fecha': datetime.now(),
            'campo_modificado': campo,
            'valor_anterior': valoranterior,
            'valor_nuevo': valornuevo
        }
        self.historialeventos.append(evento)

    def actualizar_titulo(self, nuevotitulo):
        if not nuevotitulo:
            raise ValueError("El título no puede quedar vacío.")
        viejo = self._titulo
        self._titulo = nuevotitulo
        self._registrar_evento('titulo', viejo, nuevotitulo)

    def actualizar_año(self, nuevoaño):
        if nuevoaño < 1450:
            raise ValueError("El año debe ser 1450 o posterior.")
        viejo = self._año
        self._año = nuevoaño
        self._registrar_evento('año', viejo, nuevoaño)
