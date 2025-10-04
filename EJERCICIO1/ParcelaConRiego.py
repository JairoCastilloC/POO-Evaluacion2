# Modelo 2— Parcela con Riego
# Extiende el comportamiento funcional del modelo 1 incorporando gestión de riego para una parcela concreta.
# Datos adicionales
# litros_disponibles (≥ 0; no editable directamente).
# tasa_riego_l_ha (> 0; por defecto del sistema).
# umbral_min_litros (≥ 0).
# estado_riego ∈ {habilitado, inhabilitado} (por defecto habilitado si la parcela está activa).
# eventos_riego (solo lectura: fecha, litros_solicitados, litros_aplicados, saldo_antes/después, modo).
# Operaciones
# configurar_tasa(l_ha) → > 0.
# configurar_umbral(litros) → ≥ 0.
# habilitar_riego() / inhabilitar_riego().
# cargar_agua(litros) → suma si litros > 0; registra evento de carga.
# regar_automatico(modo)
# Demanda = superficie_ha × tasa_riego_l_ha.
# modo ∈ {estricto, parcial}.
# En estricto: aplica solo si litros_disponibles - demanda ≥ umbral_min_litros; si no, rechaza.
# En parcial: aplica la mayor cantidad posible manteniendo saldo_final ≥ umbral_min_litros.
# Descuenta de litros_disponibles y registra en eventos_riego.
# Reglas de negocio
# Prohibido regar si: parcela inactiva, estado_riego = inhabilitado, tasa_riego_l_ha ≤ 0.
# litros_disponibles solo cambia por cargar_agua o regar_automatico.
# Saldo nunca puede quedar negativo.
# Si la parcela pasa a inactiva, el riego queda automáticamente inhabilitado.
# Criterios de aceptación mínimos
# Crear parcela 10.50 ha, cultivo = "Trigo", estado = activa.
# actualizar_cultivo("Maíz") registra en historial con fecha.
# Asociar riego: tasa = 1500 L/ha, umbral = 2000 L; cargar_agua(20000).
# regar_automatico(estricto) con 10.50 ha → demanda 15 750 L; aplica y deja saldo 2 250 L (evento registrado).
# Desactivar parcela y luego intentar regar_automatico → rechazo con mensaje claro.
# regar_automatico(parcial) con saldo 3000 L, demanda 15 750 L, umbral 2000 L → aplica 1000 L y deja saldo 2000 L (evento “parcial”).
# Intentar fijar litros_disponibles por fuera de operaciones → imposible / error.
# Toda operación queda en historial_eventos / eventos_riego con timestamp y detalle.
# Importamos la clase Parcela del modelo anterior

from datetime import datetime
from EJERCICIO1.Parcela import Parcela


class ParcelaConRiego(Parcela):
    def __init__(self, idparcela, superficieha, cultivoactual):
        super().__init__(idparcela, superficieha, cultivoactual)
        self.litrosdisponibles = 0
        self.tasariegolha = 0
        self.umbralminlitros = 0
        self.estadoriego = 'habilitado' if self.estado == 'activa' else 'inhabilitado'
        self.eventosriego = []

    def _registrar_evento_riego(self, litrossolicitados, litrosaplicados, saldoantes, saldodespues, modo):
        evento = {
            'fecha': datetime.now(),
            'litrossolicitados': litrossolicitados,
            'litrosaplicados': litrosaplicados,
            'saldoantes': saldoantes,
            'saldodespues': saldodespues,
            'modo': modo
        }
        self.eventosriego.append(evento)

    def configurar_tasa_lha(self, tasa):
        if tasa < 0:
            raise ValueError("La tasa de riego por hectárea no puede ser negativa.")
        self.tasariegolha = tasa

    def configurar_umbral_litros(self, umbral):
        if umbral < 0:
            raise ValueError("El umbral mínimo de litros no puede ser negativo.")
        self.umbralminlitros = umbral

    def habilitar_riego(self):
        if self.estado != 'activa':
            raise Exception("No se puede habilitar riego si la parcela está inactiva.")
        self.estadoriego = 'habilitado'

    def inhabilitar_riego(self):
        self.estadoriego = 'inhabilitado'

    def cargar_agua(self, litros):
        if litros <= 0:
            raise ValueError("Los litros a cargar deben ser mayores que cero.")
        saldo_antes = self.litrosdisponibles
        self.litrosdisponibles += litros
        self._registrar_evento_riego(0, 0, saldo_antes, self.litrosdisponibles, 'Carga de agua')

    def regar_automatico(self, modo='estricto'):
        if self.estado != 'activa':
            raise Exception("No se puede regar si la parcela está inactiva.")
        if self.estadoriego != 'habilitado':
            raise Exception("El riego no está habilitado.")
        if self.tasariegolha <= 0:
            raise Exception("La tasa de riego por hectárea debe ser mayor que cero.")

        demanda = self.superficieha * self.tasariegolha
        saldo_antes = self.litrosdisponibles

        if modo == 'estricto':
            if saldo_antes - demanda < self.umbralminlitros:
                raise Exception("No hay suficientes litros disponibles para regar en modo estricto considerando el umbral mínimo.")
            litros_aplicados = demanda
            saldo_despues = saldo_antes - demanda
        elif modo == 'parcial':
            if saldo_antes <= self.umbralminlitros:
                raise Exception("No hay suficientes litros disponibles para regar en modo parcial considerando el umbral mínimo.")
            litros_aplicados = max(0, saldo_antes - self.umbralminlitros)
            saldo_despues = saldo_antes - litros_aplicados
        else:
            raise ValueError("Modo de riego inválido. Debe ser 'estricto' o 'parcial'.")

        self.litrosdisponibles = saldo_despues
        self._registrar_evento_riego(demanda, litros_aplicados, saldo_antes, saldo_despues, modo)
        return litros_aplicados, saldo_despues

    def desactivar_motivo(self, motivo):
        super().desactivar_motivo(motivo)
        self.estadoriego = 'inhabilitado'
        









        