# Ejercicio 1 — Gestión de parcelas con riego automatizado
# Objetivo: Gestionar parcelas agrícolas y permitir riego automatizado con control estricto de litros disponibles.
# Modelos del dominio.
# Modelo 1 — Parcela
# Datos mínimos
# id_parcela (único)
# superficie_ha (número > 0, hasta 2 decimales).
# cultivo_actual (cadena no vacía).
# estado ∈ {activa, inactiva} (por defecto activa).
# historial_eventos (solo lectura: lista de cambios con fecha, tipo, detalle).
# Operaciones
# actualizar_cultivo(nuevo_cultivo) → valida no vacía; registra en historial.
# activar(motivo) / desactivar(motivo) → cambia estado; registra en historial.
# rectificar_superficie(nueva_superficie, motivo) → solo > 0; registra valor previo/nuevo.
# Reglas de negocio
# No se permite actualizar_cultivo si estado = inactiva.
# superficie_ha no se modifica por acceso directo; solo vía rectificar_superficie.
# Todo cambio genera entrada en historial_eventos con marca de tiempo.


from datetime import datetime

class Parcela:
    def __init__(self, idparcela, superficieha, cultivoactual):
        self.idparcela = idparcela
        self.superficieha = round(superficieha, 2)  # hasta 2 decimales
        if not cultivoactual:
            raise ValueError("El cultivo actual no puede estar vacío.")
        self.cultivoactual = cultivoactual
        self.estado = 'activa'
        self.historialeventos = []

    def _registrar_evento(self, tipo, detalle):
        evento = {
            'fecha': datetime.now(),
            'tipo': tipo,
            'detalle': detalle
        }
        self.historialeventos.append(evento)

    def actualizar_cultivo(self, nuevo_cultivo):
        if self.estado != 'activa':
            raise Exception("No se puede actualizar cultivo si la parcela está inactiva.")
        if not nuevo_cultivo:
            raise ValueError("El nombre del nuevo cultivo no puede estar vacío.")
        detalle = f"Cambio de cultivo de {self.cultivoactual} a {nuevo_cultivo}"
        self.cultivoactual = nuevo_cultivo
        self._registrar_evento('Actualizar Cultivo', detalle)

    def activar_motivo(self, motivo):
        if self.estado != 'inactiva':
            raise Exception("La parcela no está inactiva para activarla.")
        self.estado = 'activa'
        self._registrar_evento('Activar', motivo)

    def desactivar_motivo(self, motivo):
        if self.estado != 'activa':
            raise Exception("La parcela no está activa para desactivarla.")
        self.estado = 'inactiva'
        self._registrar_evento('Desactivar', motivo)

    def rectificar_superficie(self, nueva_superficie, motivo):
        if nueva_superficie < 0:
            raise ValueError("La superficie no puede ser negativa.")
        detalle = f"Cambio de superficie de {self.superficieha} a {round(nueva_superficie, 2)} motivo: {motivo}"
        self.superficieha = round(nueva_superficie, 2)
        self._registrar_evento('Rectificar Superficie', detalle)
    @property
    def historial_eventos(self):
        return self.historialeventos   


        