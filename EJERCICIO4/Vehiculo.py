#Ejercicio 4 — Parque de Estacionamiento, que incluye la clase Vehiculo 
#con validación de patente y peso, control de estado,
#y la clase Auto que añade gestión de asientos y ocupantes,
#con operaciones seguras de subir y bajar personas,
#además de controles según el sistema de retención infantil y límites de ocupación:


from datetime import datetime
import re

class Vehiculo:
    def __init__(self, idvehiculo, patente, pesokg, usuario='sistema'):
        if not self._validar_patente(patente):
            raise ValueError("Patente inválida: debe seguir formato configurado.")
        if pesokg <= 0:
            raise ValueError("El peso debe ser mayor a 0.")
        self.idvehiculo = idvehiculo
        self._patente = patente
        self._pesokg = pesokg
        self.estado = 'habilitado'
        self.historialeventos = []
        self._registrar_evento(usuario, 'Creación', f'Creado con patente {patente} y peso {pesokg} kg')

    @property
    def patente(self):
        return self._patente

    @property
    def pesokg(self):
        return self._pesokg

    @staticmethod
    def _validar_patente(patente):
        # Ejemplo simple: 2 a 3 letras mayúsculas seguido de 3 a 4 dígitos
        patron = r'^[A-Z]{2,3}\d{3,4}$'
        return re.match(patron, patente) is not None

    def _registrar_evento(self, usuario, tipoevento, detalle):
        evento = {
            'fechahora': datetime.now(),
            'usuario': usuario,
            'tipoevento': tipoevento,
            'detalle': detalle
        }
        self.historialeventos.append(evento)

    def actualizar_peso(self, nuevopesokg, usuario='sistema'):
        if self.estado != 'habilitado':
            raise Exception("No se pueden hacer cambios si el vehículo está inhabilitado.")
        if nuevopesokg <= 0:
            raise ValueError("El peso debe ser mayor a 0.")
        anterior = self._pesokg
        self._pesokg = nuevopesokg
        self._registrar_evento(usuario, 'Actualizar peso', f'De {anterior} kg a {nuevopesokg} kg')

    def habilitar(self, motivo='', usuario='sistema'):
        if self.estado == 'habilitado':
            raise Exception("El vehículo ya está habilitado.")
        self.estado = 'habilitado'
        self._registrar_evento(usuario, 'Habilitar', motivo)

    def inhabilitar(self, motivo='', usuario='sistema'):
        if self.estado == 'inhabilitado':
            raise Exception("El vehículo ya está inhabilitado.")
        self.estado = 'inhabilitado'
        self._registrar_evento(usuario, 'Inhabilitar', motivo)

    def consultar_ficha(self):
        return {
            'idvehiculo': self.idvehiculo,
            'patente': self._patente,
            'pesokg': self._pesokg,
            'estado': self.estado,
            'ultimos_eventos': self.historialeventos[-5:]  # últimos 5 eventos
        }
