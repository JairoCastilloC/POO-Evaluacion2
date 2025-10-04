from datetime import datetime
import re  
from EJERCICIO4.Vehiculo import Vehiculo


class Auto(Vehiculo):
    def __init__(self, idvehiculo, patente, pesokg, cantidadasientos, usuario='sistema'):
        super().__init__(idvehiculo, patente, pesokg, usuario)
        if cantidadasientos <= 0:
            raise ValueError("La cantidad de asientos debe ser mayor a 0.")
        self._cantidadasientos = cantidadasientos
        self._ocupantes = []  # Lista de tuplas (nombre, edad)
        self._registrar_evento(usuario, 'Creación Auto', f'Creado con {cantidadasientos} asientos')

    @property
    def cantidadasientos(self):
        return self._cantidadasientos

    @property
    def ocupantes(self):
        return self._ocupantes.copy()

    def subir_persona(self, nombre, edad, usuario='sistema'):
        if self.estado != 'habilitado':
            raise Exception("No se pueden hacer cambios si el vehículo está inhabilitado.")
        if len(self._ocupantes) >= self._cantidadasientos:
            raise Exception("No hay asientos disponibles.")
        if any(ocupante[0] == nombre for ocupante in self._ocupantes):
            raise Exception(f"La persona {nombre} ya está en el vehículo.")
        # Validación del sistema de retención infantil
        if edad < 4:
            raise Exception("Los menores de 4 años deben usar un sistema de retención infantil adecuado.")
        elif 4 <= edad < 12:
            if len(self._ocupantes) >= self._cantidadasientos - 1:
                raise Exception("No hay asientos adecuados para un niño entre 4 y 12 años.")
        self._ocupantes.append((nombre, edad))
        self._registrar_evento(usuario, 'Subir persona', f'Subió {nombre}, edad {edad}')

    def bajar_persona(self, nombre, usuario='sistema'):
        if self.estado != 'habilitado':
            raise Exception("No se pueden hacer cambios si el vehículo está inhabilitado.")
        for i, ocupante in enumerate(self._ocupantes):
            if ocupante[0] == nombre:
                del self._ocupantes[i]
                self._registrar_evento(usuario, 'Bajar persona', f'Bajó {nombre}')
                return
        raise Exception(f"La persona {nombre} no está en el vehículo.")

