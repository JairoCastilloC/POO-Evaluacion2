# Modelo 2 — Planeta
# Extiende el modelo de Cuerpo Celeste agregando radio y distancia al sol..
# Datos adicionales
# radio_km (número > 0).
# distancia_sol_km (número > 0).
# Operaciones.
# actualizar_radio(nuevo_radio) → valida > 0.
# actualizar_distancia_sol(nueva_distancia) → valida > 0.
# calcular_densidad() → densidad = masa / volumen (volumen ≈ 4/3 × π × radio³).
# comparar_distancia(otro_planeta) → indica cuál está más cerca del sol.
# Reglas de negocio.
# El radio y la distancia al sol deben ser mayores que cero.
# Ningún campo puede alterarse directamente; solo mediante operaciones.
# Comparaciones solo son válidas entre objetos del tipo Planeta.
# Datos derivados/reportables
# Densidad (kg/km³).
# Demanda de energía teórica: podría calcularse más adelante a partir de la masa y la distancia (opcional como extensión).
# Criterios de aceptación mínimos.
# Crear cuerpo celeste "Estrella X" con masa 2 × 10^30 kg.
# Crear planeta "Tierra" con masa 5.97 × 10^24 kg, radio 6371 km, distancia_sol 149 600 000 km.
# Crear planeta "Marte" con masa 6.42 × 10^23 kg, radio 3389 km, distancia_sol 227 900 000 km.
# calcular_densidad() en Tierra devuelve un valor aproximado (no nulo ni negativo).
# comparar_distancia(Tierra, Marte) devuelve que Tierra está más cerca del sol.
# Intentar crear planeta con radio 0 o distancia negativa → rechazo.
# Actualizar masa del planeta a un valor válido → se registra en historial.
# Intentar modificar atributos directamente sin operaciones → rechazo.

import math
from EJERCICIO5.CuerpoCeleste import CuerpoCeleste


class Planeta(CuerpoCeleste):
    def __init__(self, id_celeste, nombre, masa_kg, radio_km, distancia_sol_km):
        super().__init__(id_celeste, nombre, masa_kg)
        if radio_km <= 0:
            raise ValueError("El radio debe ser mayor que 0.")
        if distancia_sol_km <= 0:
            raise ValueError("La distancia al sol debe ser mayor que 0.")
        
        self._radio_km = radio_km
        self._distancia_sol_km = distancia_sol_km

    @property
    def radio_km(self):
        return self._radio_km

    @property
    def distancia_sol_km(self):
        return self._distancia_sol_km

    def actualizar_radio(self, nuevo_radio):
        if nuevo_radio <= 0:
            raise ValueError("El radio debe ser mayor que 0.")
        valor_anterior = self._radio_km
        self._radio_km = nuevo_radio
        self._registrar_evento('radio_km', valor_anterior, nuevo_radio)

    def actualizar_distancia_sol(self, nueva_distancia):
        if nueva_distancia <= 0:
            raise ValueError("La distancia al sol debe ser mayor que 0.")
        valor_anterior = self._distancia_sol_km
        self._distancia_sol_km = nueva_distancia
        self._registrar_evento('distancia_sol_km', valor_anterior, nueva_distancia)

    def calcular_densidad(self):
        volumen = (4/3) * math.pi * (self._radio_km ** 3)
        if volumen == 0:
            return 0
        return self._masa_kg / volumen

    def comparar_distancia(self, otro_planeta):
        if not isinstance(otro_planeta, Planeta):
            raise TypeError("La comparación solo es válida entre objetos del tipo Planeta.")
        
        if self._distancia_sol_km < otro_planeta.distancia_sol_km:
            return f"{self.nombre} está más cerca del Sol que {otro_planeta.nombre}."
        elif self._distancia_sol_km > otro_planeta.distancia_sol_km:
            return f"{otro_planeta.nombre} está más cerca del Sol que {self.nombre}."
        else:
            return f"{self.nombre} y {otro_planeta.nombre} están a la misma distancia del Sol."

    def consultar_ficha(self):
        ficha = super().consultar_ficha()
        ficha.update({
            'radio_km': self._radio_km,
            'distancia_sol_km': self._distancia_sol_km,
            'densidad_kg_km3': self.calcular_densidad()
        })
        return ficha


